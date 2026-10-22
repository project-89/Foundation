# The race

When a cue arrives, which register answers? In the standing organism no table decides. The cue is clamped on the senses with every register excitable, and the registers compete through the inhibition between them. The most strongly driven one switches on and silences the rest (explain.js, "The race"; v15/physical_filing.py). This chapter derives that race and what follows from it.

## Inhibition between registers

The energy has a term λ Σ Aₘ Aₘ′ over pairs of registers, where Aₘ is a register's power, the sum of |w|² over its two units (v05/organism.py). Its force on a hidden unit is −2λ times the power of all the other registers, times the unit's own w. So the power in one register lowers every other register's growth rate. In the language of chapter 02, inhibition is a load that shifts a unit's μ down (Foundation/Rung0_Substrate/CompetitiveLatch.lean, `load_is_parameter_shift`), and a load can only prevent a switch, never cause one (`quiet_persists_under_more_load`).

During the race each register's drive is its key's response to the clamped senses, hᵣ = |C[Hᵣ, P] w_P|. With the canon's keys (row norm 1.2) and the clamp, every register is driven far above the memory unit's switch-on force of 0.036. So filing is not a race between latches. It is a soft winner-take-all: the winner engages, and each loser sits at its linear response plus a thermal floor, both scaling as 1/κ with κ = |μₕ| + 2λ·A_w, where A_w is the winner's power (v15/DESIGN.md 11.20).

A loser's small response still reaches the mouth through its answer bonds. That is the leak: the drive on L from every register except the routed one, relative to the routed one's (DESIGN 11.19). Raising λ shrinks it.

## λ∗ = 4, and why the integrator caps it

DESIGN 11.20 derived the inhibition on held-out seeds with no learning outcome, by a rule declared before the numbers: the least λ at which the competition alone reaches the leak of the software coupling gate (0.15), with routing within 0.02 of its value at λ = 1, under a stiffness cap dt·κ ≤ 0.5. On organisms with the canon's birth keys:

| λ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| routing | 0.888 | 0.919 | 0.932 | 0.927 | 0.898 | 0.732 |
| leak | 0.564 | 0.270 | 0.169 | 0.142 | 0.288 | 1.83 |

So λ∗ = 4. The cap is about the integrator, not the physics. The organism is integrated by explicit Euler steps of dt = 0.01, and a mode that decays at rate κ is multiplied by (1 − dt·κ) at every step: above dt·κ = 1 the step overshoots zero, above 2 it diverges. Stronger inhibition makes the losers' decay stiffer. At λ = 4 a loser has dt·κ = 0.42 (`LAM_STAR` in v15/physical_filing.py); from λ = 6 the Euler step breaks and routing collapses (DESIGN 11.20).

At λ∗ = 4, competition alone isolated the read better than the scaffold's excitability quench (leak 0.12 against 0.22–0.26), and the physics filed memories with no scaffold isolation: 6 cues at 0.91–0.98, 12 at 0.78–0.83 (DESIGN 11.20). It did not yet keep old memories through new ones; chapter 06 says why.

::: callout bio Hard competition in cortex
Fast perisomatic inhibition from PV basket cells paces gamma. Within each cycle only the cells within a few percent of the maximum excitation fire before inhibition returns, an "E%-max" winner-take-all **[supported]**, and cells that do not fire send nothing downstream **[established]**. The organism's units are smooth, so a loser leaks; stronger, derived inhibition is the translation that worked **[mapping]** (v15/OSCILLATORY_BIOLOGY.md Lesson 2 and §5).
:::

## The race is bistable: incumbency

DESIGN 11.35 derived the race from the mean-field amplitude equations of the competition, with canon parameters, canon-level currents and no fitted parameter (v15/derive_race.py). Each register's two units sit at amplitude xᵣ:

::: eq
dxᵣ/dt = (μₕ + g xᵣ² − s xᵣ⁴ − 2λ Pᵣ) xᵣ + hᵣ,    μₕ = −0.2,  g = s = 1,  λ = 4
Pᵣ = the summed power 2x² of every other register
:::

The protocol is the living organism's: the previous episode, a 1-tu gap without drive, then 8 tu of competition, with the winner taken by mean amplitude over the last 2 tu. The result is the ratio r = h_old/h_copy of drives at which an old home beats a rival copy:

| who is engaged when the cue arrives | ∣w_P∣ = 1.5 | ∣w_P∣ = 2.0 | ∣w_P∣ = 2.5 |
|---|---|---|---|
| the copy (it won the previous episode) | 1.43 | 1.35 | 1.30 |
| the old home | 0.77 | 0.80 | 0.83 |
| nobody (a fresh start) | 1.00 | 1.00 | 1.00 |

The driven winner-take-all is bistable. Whichever register is engaged when a cue arrives keeps it until a rival is driven about a third harder. Measured on replays of real runs, the margin was 1.33 (median), against 1.30–1.43 derived. The bistability is in the competition the body already has, not in a latch (DESIGN 11.35).

The incumbent's advantage has two carriers (DESIGN 11.35):

- the engaged register itself, which has not let go during the 1-tu gap;
- the sensory phases. Through the Hermitian P–H bonds the engaged register pulled P toward its key, and P still rings with that imprint at the next clamp: the neutral phase memory of chapter 03.

Clear both, resetting the hidden and the sensory units, and the key decides: on the 21 lost races in which the old home had the stronger key, clearing both let it win 19.

## What incumbency does to revision

Revision is where this bites. When one cue's rule changes, practice presents that cue back to back. If one failed trial is refiled into a fresh copy register, the copy ends the episode engaged, starts the next one as incumbent, and keeps every later practice trial. At test the cue follows other cues, so neither the old home nor the copy is engaged, and the stronger key wins: the old home, with the old answer. One refile is enough (DESIGN 11.35).

The obvious fix is to erase the incumbent between presentations. DESIGN 11.36 derived a between-item clear, which lowers every P and H unit's excitability by q during the gap, with q∗ = 4 by a rule declared before the numbers, and tested it. It failed its test. The old home now took its own practice trials, and revision improved on fresh seeds (3/8 to 7/8) but not on dev seeds (4/8 to 4/8), while retention fell to 6/8 on both. Incumbency had also been doing useful work: it holds a cue on its register against noisy misroutes during back-to-back presentations. The clear is not claimed. Chapter 09 takes up the other route, fatigue, which lowers the margin from 1.35 toward 1.04 (DESIGN 11.41).

## Play the race

The widget runs derive_race's mean field with its protocol:
- 16 registers: an incumbent, a rival and 14 background, each with two of the canon's units (μ −0.2, g 1, s 1);
- 25-tu presentations, separated by a 1-tu drive-free gap (the blue bands).

Things to try:
- **The incumbency margin.** Start with the incumbent engaged and set the drive ratio. Below about 1.35 the incumbent keeps the cue after every gap. Above it, the rival takes over at the next presentation. These are the derived 11.35 numbers; this widget's own threshold is 1.352.
- **Adaptation.** Raise κ past about 0.6 and the threshold falls to about 1.04 at κ 0.65 (11.41; the widget gives 1.042).
- **A fresh start.** "Start: all quiet" removes history, and the stronger drive wins.
- **Inhibition.** Set λ to 0 and every register sounds at once.

::: callout note What sets the margin (checked with the widget's equations)
- **The whole population.** With all 14 background registers the margin is 1.35. With only two, the inhibitory load
  is lighter and the incumbent holds up to about 1.8.
- **The gap matters only with adaptation.** Without adaptation the margin is 1.35 whether or not the drives let go
  between presentations.
- **With κ 0.65 it falls to about 1.04 only because of the gap.** The tired incumbent sags while the drive is off. If
  the drives never let go, the margin stays at 1.35.
:::

::: widget race {}

## In the lab

In the Observatory, the Race panel plots every register's amplitude through the episode with the winner highlighted, and the timeline shades the gap, race and recall phases. The Inhibition λ slider under Physics lets you lower λ and watch the losers rise, or push it toward 6, where the Euler step breaks. The Experiments view has the derivations themselves: 11.20 (the switch for filing), 11.35 (the race) and 11.36 (the clear, tested as d253).
