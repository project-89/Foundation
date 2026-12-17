---
doc_id: foundation-equal-partners-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-partner-choice-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, partner choice, noisy observation, coherence capital]
last_sync: 2026-12-16
sync_notes: Local continuation of the noisy partner study. No registry changes.
---

# Which partner wins when they start equally strong?

We asked whether watching how neighbors respond could tell us which one
to join after a costly opening. The old shortcut was gone. Every partner
started equally strong.

**The forecast picked useful partners. Which one was best depended on
how far ahead we looked.** A partner that turned easily could take the
lead early. Another could build a stronger connection later. Every
recommended exchange stayed ahead of keeping the old contact at our later
checks, even when a different exchange eventually did better.

We also found a simpler explanation for the choices. Forecasting how much
coherence capital would remain, then checking that it exceeded the starting
level and the alternative of holding, gave the same answers. We still had
to project the motion. We did not need every part of the proposed scoring
rule to explain these results.

The system was given the options and the push that opened the latch.
The next question is whether it can use a forecast to decide **when to
commit**, especially if it can wait for more evidence or revise its choice.

## Technical Details & Receipts

### Main test and sensitivity

The [earlier study](../partner-choice/README.md) could decide when to open.
The strongest contact with hindsight about abstention matched or beat it
on partner choice. This [separately preregistered test](protocol.md)
equalized the strength parameter and starting K across tips and permuted
their hidden supports. It inherited the living nonlinear equations, sensor,
coordinate probe, decision, simulation step, duration and original gates.

- At the locked Euler step .025 the model selected the best action in
  **162/162** settings. It chose 84 exchanges and 78 holds. All 84 beat
  both the probed and undisturbed hold at 48 on F and C. Of the 84,
  78 had multiple profitable partners. Each tip won in 28 settings.
  The 162 cases are 27 physical configurations with 6 label permutations
  and one sensor draw per case. They are dependent, designed cases.
- **Use 156/162 as the higher-accuracy sensitivity result.** Halving the
  step and a separate adaptive solver both moved the same 6 labels.
  They are the permutations of one configuration (b = 2.85, seed = 1.5,
  family A). Hold won by 0.002842 in the locked run. With finer integration,
  the middle-speed partner won by 0.001409 at half step and 0.005496 in
  the adaptive calculation. The frozen choices missed these marginal gains.
  No selected release became harmful. None of the 78 competitive cases
  changed winner. The original labels stay in [results](results.json).
- **Numerical scope.** DOP853 at relative tolerances 1e−8 and 1e−11 agreed
  on every best action. Maximum score difference was 2.60e−9. The diagnostic
  integrates the nudge and both types of continuation with tighter accuracy,
  retaining the original sealed choices. It does not supply new simulated
  sensor readings to the predictor. [Equal-strength check](equal-partners-check.json)
  and [original-panel check](partner-choice-check.json) give the details.
  On the first panel the adaptive check changed no best action.
- **Local signals helped.** Opportunity, choice, projection, information,
  feedback, exchange, added shortcut and local-veto gates passed. All
  14 groups with viable actions changed their winner under permutations.
  A cyclic shift of the observed tip traces got none of those 84 choices
  right. The strongest tested simple combination with hindsight abstention
  got 54/84. The tests do not exclude every possible algebraic shortcut.
- **The broader partner gate failed.** Projected endpoint capital with
  a perfect veto matched the full policy. A simpler *post hoc* rule also
  matched every decision on both panels. Pick the highest projected C at
  48 only if it beats both pre-nudge C and projected hold, else stay.
  This rule uses the sealed forecast only. It does not use hindsight,
  but was devised after grading. All 84 selected forecasts were limited
  by the pre-nudge comparison. There is no evidence here that the other
  score components were necessary.
- The primary noise bound was .001 rad. At .01 the best-action count
  fell to 148/162, with 5 harmful openings. With exact observations the
  count was 162/162. Under primary noise the maximum score error was
  0.24031. An assumed 0.02 buffer was exceeded in 30 cases. The
  [Lean safety condition](../partner-choice/laws.md) is conditional on
  valid error bounds. This run does not provide such a guarantee.

### Matched outcomes at time 48

| Rule | Best overall | Best when possible | Best in competition | Profitable | Harmful | Mean regret |
|---|---:|---:|---:|---:|---:|---:|
| Living projection | 162 | 84 | 78 | 84 | 0 | 0.0000000 |
| Exact observations | 162 | 84 | 78 | 84 | 0 | 0.0000000 |
| Noisier observations | 148 | 75 | 69 | 78 | 5 | 0.0065097 |
| Buffered forecast | 153 | 75 | 75 | 75 | 0 | 0.0008867 |
| Uncalibrated | 90 | 12 | 12 | 34 | 2 | 0.0338816 |
| Shifted readings | 78 | 0 | 0 | 72 | 12 | 0.0161618 |
| Fixed bonds in forecast | 78 | 0 | 0 | 0 | 0 | 0.0570522 |
| Early projection | 78 | 0 | 0 | 0 | 0 | 0.0570522 |
| Linear trend | 120 | 54 | 48 | 66 | 12 | 0.0183584 |
| Keep | 78 | 0 | 0 | 0 | 0 | 0.0570522 |
| Hindsight, static inputs | 94 | 22 | 20 | 60 | 12 | 0.0281356 |
| Hindsight, unordered supports | 104 | 26 | 26 | 74 | 4 | 0.0101941 |
| Highest b | 28 | 28 | 26 | 76 | 86 | 0.2952153 |
| Highest b with veto | 106 | 28 | 26 | 76 | 0 | 0.0095721 |
| Fastest | 51 | 51 | 45 | 81 | 81 | 0.2997144 |
| Fastest with veto | 129 | 51 | 45 | 81 | 0 | 0.0057243 |
| Largest b v / (1+p) | 54 | 54 | 48 | 84 | 78 | 0.2861129 |
| Combined with veto | 132 | 54 | 48 | 84 | 0 | 0.0039258 |
| Final C | 84 | 84 | 78 | 84 | 78 | 0.2534384 |
| Final C with veto | 162 | 84 | 78 | 84 | 0 | 0.0000000 |
| Final F | 60 | 18 | 18 | 72 | 48 | 0.0301524 |
| Final F with veto | 96 | 18 | 18 | 72 | 0 | 0.0105253 |
| Lowest pin | 12 | 12 | 12 | 72 | 90 | 0.2838475 |
| Lowest pin with veto | 90 | 12 | 12 | 72 | 0 | 0.0139714 |
| Largest tip motion | 18 | 18 | 18 | 75 | 87 | 0.2649258 |
| Largest motion with veto | 96 | 18 | 18 | 75 | 0 | 0.0079012 |

Best overall includes correct holds. The next two columns use denominators
84 and 78. The veto may only replace its rule's proposal with holding after
seeing the outcome. The primary action cannot use these labels. The
single-objective F and C arms also use a long projection. Regret measures
the shortfall against the best minimum normalized margin.

All 228 positive branches cleared the physical exchange test and dipped
below initial C at time 2. None was above initial C at 24. At 48 mean
capital among the selected openings was 111.00% of pre-probe C in the
locked run. Across all 162 selected actions, including holds, the mean
ratio was only 57.57%. Unused connections decay in held worlds and the
whole graph loses feedback bandwidth. A successful decision relative
to available options does not imply growth everywhere.

The nudge changed the optimum in 30 settings. There were 66 opportunities
without it and 84 with it. Opening performance combines information from
the probe and the state change it induces. The external probe and actuator
are not powered by the model.

### The forecast horizon changed the winner

The [duration check](duration.json.gz) is exploratory. It continues the
active paths with DOP853, keeping the decisions made for 48. At each
checkpoint, eligible openings must beat starting C, concurrent hold C and
concurrent hold F. Rank them by C. This later analysis does not reuse the
minimum-margin score as a new confirmatory label.

| Time | Settings with an eligible option | Original 84 still ahead | Original 84 still best | Mean C / pre-probe C of those 84 |
|---:|---:|---:|---:|---:|
| 24 | 0 | 0 | 0 | 70.26% |
| 48 | 90 | 84 | 84 | 111.37% |
| 72 | 126 | 84 | 66 | 120.03% |
| 96 | 126 | 84 | 66 | 121.06% |

All 84 selected openings increased their C between consecutive checkpoints.
At 96 the best eligible partner had changed for 18. The mean shortfall of
the original selections against the best available C at 96 was 0.31% of
initial C across the 84. This is evidence for a finite-horizon tradeoff,
not a demonstration of a universal optimum or monotone ascent at all times.

**Illustrative matched cases chosen after grading.** In rows 41 and 106
(zero-based), the three tips have identical speed 1.2, b = 4.05 and pin
strengths .018, .08, .16. Their clean angle responses are identical across
the two rows. The predictor knows the starting seed and the sensor draws
are independent. With seed 1.25 the loose tip led at 48, the middle tip
at 72, and the stiff tip at 96. With seed 1.50 the stiff tip led at all
three times. At 48 the loose tip in row 41 had higher coupling density
(0.52257 vs 0.46563 for the stiff tip). By 96 the order reversed
(0.61919 vs 0.62562). The later winner was still strengthening after
the early leader's gains had slowed.

If the evaluation time itself is hidden, the same observations at the
decision point can require different actions. Taking the evaluation times
48 and 96 in row 41 as two worlds, the exact deterministic minimax loss
in endpoint C divided by initial C is 0.019803. It is the smaller worst
loss among the fixed options. The loose tip incurs this loss at 96, the
middle tip loses 0.024905 at 48, and the stiff tip loses 0.131530 at 48.
This application of [collision_value](../../../Tools/NoisyPartnerChoice.lean#L58)
assumes a single commitment. It does not apply if revision is allowed.

### What observation time buys

At noise radius .001, the number of pairs with compatible observations
but incompatible best actions fell from 84 at 2 samples to 72 at 9 and
0 at 41 and 81 on this finite grid. At .01, 141 conflicts persisted through
81 samples. The largest two-world deterministic regret floor there was
0.167859. The randomized lower bound was 0.083930. These adversarial
bounds differ from expected error under independent uniform draws.
The numerical estimate of actual error is not an input to selection.

### Reproduction

[Source lock](source.json) `74847616969fb0906615f7795b293cb0a47c48b2`.
Bundle `0feb830cc15ab807666f42b14bcea53e2a37fa8f3ce896ae17000506f69815ca`.
[Observations](observations.json.gz), [sealed forecasts](forecasts.json.gz),
[raw paths](paths.json.gz) and [summary](results.json) have SHA-256 sidecars.
Two clean runs at the lock were byte-identical. Independent integration
agreed within 2.56e−14. The separate canonical recount matched. Foundation
strict checks passed on the experiment source lock. The adaptive diagnostics
were added after grading and replayed separately, byte for byte.

```sh
python Tools/equal_partners.py check docs/audits/equal-partners
python Tools/check_partner_decisions.py docs/audits/equal-partners
(cd docs/audits/equal-partners && shasum -a 256 -c ./*.sha256)
```

For the original run at the clean lock use `python Tools/equal_partners.py run DIR`
with fresh ignored destinations. For the diagnostics use
[check_choice_convergence.py](../../../Tools/check_choice_convergence.py)
with either panel directory and a new JSON output, and
[check_choice_duration.py](../../../Tools/check_choice_duration.py)
with the equal-strength directory and a new .json.gz output.
