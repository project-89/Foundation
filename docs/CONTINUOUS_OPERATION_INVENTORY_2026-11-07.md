# What the organism takes from the trial clock (inventory for continuous operation, 2026-11-07)

Read-only inventory, made by a search agent for roadmap step 2 (continuous operation). Paths are under
`experiments/lm_core/organism/`:
- Organism files: O = organism.py, F = filing.py, D = dynamics.py, S = substrate.py, G = gate.py, W = worlds.py,
  B = body.py, EV = scale/event.py.
- Harness: HW = studies/d369_history/history_world.py, CW = studies/d326_context_scale/context_world_k.py.

Classes: P physics, S scaffold, B broadcast. Line numbers are as of commit c8b4d1275. The earlier plan is DESIGN 11.54
section 4 (clear, encode, recall and act, learn; inputs sampled at cycle onset, reward when the world gives it). The
Lean is PacemakerCycle.lean: the limit cycle, the quintic's hysteresis, Adler locking, and the pacemaker's turn per
onset.

## 0. The schedule the harness imposes, per learning presentation (O:2602-2648)

| Step | Duration | What happens |
|---|---|---|
| 1. Onset read | instant (O:2610) | The context is read. |
| 2. Gap | 100 steps (1 TU) | No cue; sensory-hidden coupling off; excitability -8 (O:3579-3612). |
| 3. Race | 800 steps | The last 200 are recorded; the winner is the argmax (O:3507-3544, 3629). Every extra race (novelty, recruit, split) adds another gap and race. |
| 4. Tune | 200 steps | Plasticity on (O:3546-3567). |
| 5. Recall | 800 steps | The action is read at the final state (O:3614-3624). |
| 6. Outcome | instant boolean (O:1809) | Reward or failure. |
| 7. EP | two 800-step windows, rewarded only (O:3774-3799) | Nudge toward, then away from, the produced action. The inhibition field is frozen and the bank held. |

Totals: rewarded 35 TU, failed 19 TU, evaluation 17 TU (no tune, no EP). PRESENTATION_TU = 33 (O:1016) is a nominal value.

Three clocks disagree:
- Elapsed time counts every step.
- Bell time: the bank is held during EP, so it is 19 TU per learning presentation and 17 TU per evaluation
  presentation (ADAPT_HELD = 2, O:1091).
- Counts: onsets, acceptances, outcomes, writes.

Settle times, for sizing the phases:
- The race winner is fixed at about step 10 and the recall answer at about step 123.
- EP windows settle at about 440-495 steps.
- The mouth follows a nudge in a median of 680 steps.
- Lock-in EP needs half-periods of about 2,000 steps or more (DESIGN 11.54).

## 1. Presentation boundaries and onset handling (all S)

| What | Where | Replace with |
|---|---|---|
| One item per call; reward after recall; the writes | O:1780-1916 | No call boundary: onset at pacemaker phase 0, the read at a set phase, reward as a pulse |
| The onset read `_gain_onset`, once per presentation, before the item's own strike; global norm; row match; bar gains | O:2984-3081 | A read once per cycle at a fixed phase before the strike phase; the same function |
| The latched key-input gain, held from onset to onset | O:3075-3078, D:1363-1368 | Sample-and-hold on the pacemaker phase |
| The phase bells' exact turn at each onset ("a pacemaker locked to the presentations") | O:746-767, 2996-3000 | theta_b = delta_b x T (PacemakerCycle.turn_per_onset). `bell_omega` (D:447-448) is the continuous rotation; it is refused with phase_bells today (O:1426-1430) |
| The write gate's per-presentation conductance | O:1918-1989 | A conductance that follows the echo continuously |
| Acceptance (tune window, presentations += 1, in_use) | O:3475-3505, F:429-433 | Plasticity in the encode phase of every cycle; acceptance as a lit test |
| Every coupling write as an instantaneous delta at the outcome | O:3801-3813, 2333-2409, 3167-3236 | Plasticity integrated over the learn phase |

## 2. Windows and constants calibrated to the schedule (S)

- `Timing` (O:142-166, 1132): gap 100, race 800, recall 800, learn 800, record 200, tune 200. These become the cycle's
  phase durations; EV:313-327's `Phase` table already lists the broadcast channels each phase must drive.
- Calibrated constants to re-derive together:
  - PRESENTATION_TU (used at O:1634, 1663, 1697, 1703, 2269, 2528, 3124, 3317);
  - BANK_CHANNEL and STRIKE_INTEGRAL (O:1028-1035);
  - ADAPT_HELD (O:1091);
  - the context_read weights (O:1704-1710);
  - HEARING_SIZE = 146 (F:87, from the 200-step tune window);
  - OWN_CUE_MEDIAN_MATCH (F:99).
- `bank_hold` (O:3786-3788): the bells stop in the EP windows. Without a hold they ring the whole cycle, so the rates
  need recalibrating.

## 3. Clocks that count presentations

Pure counters, to become decays in time (S):
- `amp_mean` per onset, with adapt_clock alphas; evaluation onsets count too (O:3003-3008, 2891-2909);
- the filing clock, `last_used` and `make_room` (F:166-167, 362-384, 435-442);
- confidence c' = 0.7c + 0.3r and surprise s' = 0.8s + c per outcome (O:2276-2285);
- the boost counter (O:2328-2354, 3494-3496);
- avoidance (O:2450-2493).

Already in elapsed time but parameterized in presentations (P form):
- the bell decay rate/33 per TU (O:1015, 2528; D:405-453);
- `reward_trace` (O:1693, 1886, 2216-2226);
- `cue_period` (O:1695, 2228-2257);
- `surprise_tau` (O:2265-2270, the template for the counters above);
- `_born_t` and FAIR_CHANCE (O:3295-3326).

## 4. Reward and credit (outcome-dependent protocol)

- Reward is a synchronous boolean after recall, one per presentation, never late or absent (O:1809, HW:67-71). A
  stream needs "no pulse" to differ from "failure pulse".
- The outcome address is the slots lit at the instant after recall (O:2538-2569). It becomes the slots whose lit trace
  is above threshold when the pulse arrives.
- After a failure, the sibling search and split re-race with the cue re-clamped and the failing slot excluded; the
  newborn takes the trial (O:2817-2869, 3261-3293, 3374-3431). This becomes a replay in the next cycle, or a
  concurrent sibling competition.
- Family credit: key match x the mouth's back-drive x the outcome (O:2174-2206). As a three-factor rule it gates on the
  pulse.

## 5. Tags and eligibility (S)

`_gain_tag`, `_context_tag`, `_tag_state`, `_gain_match`, `_gain_drop`, `_gain_home`, `_produced_action`, the outcome
slots and the newborn are single-slot buffers, written at onset or race end and consumed once at the outcome. They
become eligibility traces that decay in time, one per item in flight.

## 6. Harness-only hooks

- `oracle_class` is written per item and read only by class_chord (off), so it is inert: delete it.
- Evaluation is `learn=False` (O:2687-2691); it becomes a forked copy with plasticity and reward gated off.
- The null tests overwrite `bank_state` (HW:109-137) and could snapshot at the same phase instead. Note: `amp_mean`
  and `elapsed` are not replaced in the nulls.
- Kill-and-restart resets only `substrate.state` (G:241-252); the bells and `amp_mean` survive. The bank and the
  pacemaker phase must be checkpointed or reset.
- The world holds hidden state: `reward_after(previous, ...)` (W:95-114).

## 7. Input cadence and handover (S)

- Static clamp: the drive 6 e^(i cue) is held for the whole presentation (D:1391-1399); it becomes a gated drive on
  the pacemaker.
- Absolute phase frame (B:21-26, D:1394): the pacemaker is the frame.
- Computed key matches on the symbolic (cue, mask) for familiar-or-new, acceptance bars, family membership and
  hearing (O:2836-2844, 2183, 2232; F:185-189). D:608-627 already computes the physical match from live senses.
- End-of-window readouts (winner argmax, action, lit tests) become reads at pacemaker phases.

## The five hardest

1. EP learning windows. They need the cue clamped, the inhibition frozen, the bank held, and a sign set by the action
   just produced. Half-periods must be about 2,000 steps or more (the mouth follows a nudge in 680), and only rewarded
   items pay for them (35 against 19 TU). The atlas's new-territory item 9 is EP while the rhythm runs.
2. The onset-latched read and its once-consumed tag. The read must stay causally before the item's own strike (about
   13 TU lit); the tag needs a decay constant.
3. Time-base calibration: three clocks and a nominal 33 TU are baked into the constants of section 2. A cycle of about
   19 TU with no hold keeps today's per-item bell time; a 35 TU cycle keeps the hold.
4. Outcome-triggered retrospective races and "lit now" addressing (section 4).
5. Computed decisions on the symbolic cue, and end-of-window readouts (section 7; LEDGER 64-75 lists them as owed to
   physics).

## Already continuous, to extend

- `Substrate.elapsed` (S:108, 149) feeds the reward trace, `surprise_tau`, `cue_period`, `_born_t`. Divided by T, it
  unifies these windows into "k cycles".
- The bells (D:405-453) run continuously through the lit-gated channel with a soft ceiling.
- `bell_omega` (D:447-448, 1475-1479) is an existing continuous phase clock. Setting omega_b = delta_b gives the phase
  row's rotation against a pacemaker (PacemakerCycle.turn_per_onset). It needs phase_bells to accept it.
- `_adapt_bank_mean` (D:760-763) is a time-exact slow average, the template for per-band `amp_mean`. It needs
  integrating along the run rather than reading the end state.
- Already in closed form in time: strike-depression recovery, lazy bells (EV:267-281), `_claim_decay`,
  `surprise_tau`.
- The Hebbian trace and plasticity integrate over lit time (D:658-715): gate them by phase.
- The feedforward match from live senses (D:608-627); `boost_rule="confidence"` (O:2344-2348).
- `Organism(timing=...)` (O:1333-1336) and `Phase` (EV:313-327) can serve as the pacemaker's phase table.
