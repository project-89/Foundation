**Short answer first.** The confidence hub is real but it is the amplifier, not the source. The source is that the row and the confidence are charged by a scalar that carries no responsibility signal, so a lit loser is punished at exactly its own place. Below, by question.

**1. Diagnosis.** Read "a home's win is stolen" as the victim's story. At the stolen outcome the victim is lit as runner-up. It then receives a failure whose reading is its own usual place. Three things happen to it, and only one is confidence:

- Its row takes a delta-rule step of 0.5 against its own place vector. Its gain at its own place drops by a large fraction in one step.
- Its confidence drops and its surprise rises, though the rule it holds is right.
- On its next own trial the thief wins again because the victim's gain is lower, the victim is lit again, and the same charge repeats. That loop is closed and positive. It explains the 40-48% persistence and the recurring dips without any confidence variable at all.

The place judge could not break it because it fires on the charged slot's reading being its place. The victim's reading at the stolen outcome is its place by construction, so the judge charged it fully. The judge spared the thief instead.

Two further candidates deserve a check before any fix. First, the bells read amplitude above a slow average, so a context class that recurs in a run has a shrinking reading. Dips should correlate with class run length in the recent window. Second, the 3-sigma barrier is a hard threshold on a thermal variable. A context bell sitting near the barrier flips the reading between two discrete states, and a row trained on one state misreads the other. Both would show as routing errors with intact answers, which matches what you see.

**2. The physical credit rule.** The principle "only departures act" gives the rule directly. The race is a competition of modes with pre-collapse shares. Call the winner's share p_w and each slot's share p_i. A mode's departure from the outcome is 1[won] minus p_i. The row then learns:

```
delta_row_i = eta * R * (1[i won] - p_i) * reading
```

On a failure the winner's row drops by (1 - p_w) and the victim's row rises by p_v. A stolen win repairs the victim instead of wounding it. A dominant win that fails leaves the row alone, because p_w is near 1 and the race had nothing to learn.

The answer coupling carries current only in the winner, so only the winner has answer eligibility. Weight its charge by responsibility:

```
delta_answer_w  = eta * R * p_w       * (slot x action)
delta_c_w       = responsibility-weighted: use p_w * (c - R) instead of (c - R)
losers:           no answer charge, no confidence charge
```

The split follows from one quantity. A narrow win that fails charges the row and spares the answer. A confident win that fails charges the answer at full rate, so a changed rule is revised in the same two failures as today. The place judge tried to compute this from a prototype. The race already computes it physically, as the loser's amplitude at collapse. Read that amplitude and the judge is not needed.

**3. Confidence on several clocks.** It is a low-pass filter on an unattributed signal. It will shrink the dips and lengthen them, and it adds two time constants and a "read the mature unit" rule. What it breaks: a mature slot with a genuinely changed rule keeps its avoidance off until the slow unit crosses 0.4, so the untried-action search stops during the exact phase where revision needs it. Its gate still opens from surprise, so revision speed holds, but the search after the wipe loses its guide. It also makes the cascade worse in one case: a mature victim stays above 0.4 while its row is still being charged, so it loses the race silently with no symptom. Responsibility weighting on one clock is better. It costs no new constants, it is causal, and it leaves the surprise gate untouched.

If you keep several clocks, use them as departures, not as a hierarchy. Protection should read c_fast minus c_slow, an acute drop against a stable history. A stolen run produces a small drop at low responsibility. A rule change produces a large drop at full responsibility.

**4. The echo.** A damped bell cannot separate lag 16 from lag 17 by amplitude in any band. Give the bells a frequency. A bell oscillating with period two presentations reads with opposite sign at lag 16 and lag 17. The bank becomes a Laplace bank with a few frequencies per decay rate, and lag parity is a phase readout. This keeps the information. The row can weight the quadrature component as it likes, so a world where the previous outcome matters can still use it.

A second mechanism separates the two kinds of strike. The context home is struck by bottom-up key resonance. The target home is struck by the organism's own decision. Strike the bell in phase from the key and in quadrature from the winner's mouth drive. The in-phase reading is context. The quadrature reading is the organism's own history. The echo then lives on a channel the row can learn to discount, and it is not erased.

The same-class gain of 0.05 to 0.17 says the rows already use the echo as a prior that the previous class pair repeats. That prior is right one trial in four and wrong three in four. It is not a bug to remove. It is a channel to label.

**5. What you are not seeing.**

- **The fillers are a metronome.** Fifteen cues in a fixed order make a clock. Position in the trial is a readable phase for any bell with a frequency. Finding 6 is the first sign the organism uses it.
- **Step 0.5 is a loop gain.** Accuracy oscillating between 0.9 and 0.6 at a stable period is a limit cycle of the row-race loop. The responsibility factor (1 - p_w) lowers the gain where the loop is tight and leaves it where learning is needed.
- **The global norm couples slots.** A stray home born from a split takes norm from the context bell on every trial after its birth. Check whether dips start at split births.
- **Lit bystanders strike bells.** If the runner-up strikes its bells, the echo contains the thief and the victim together after a steal, and the next reading is doubly unfamiliar.
- **Diagnostics to add.** Split the current "winner only" diagnostic into row-only and confidence-only variants. Condition the cascade statistic on whether the home was lit at the stolen outcome. Soften the 3-sigma barrier to a sigmoid and watch the tail of row margins.

The core move is one line. Replace the scalar broadcast with the scalar times each slot's departure from the race outcome. That turns the race itself into the credit router.
