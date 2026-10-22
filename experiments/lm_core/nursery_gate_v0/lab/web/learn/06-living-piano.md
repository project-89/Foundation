# Memory is tuning: the living piano

Michael's picture of memory is a piano. Memories written into the couplings stay latent "like notes on a piano hold their tune", and a cue plays them (v15/DESIGN.md 11.19). The biology note's verdict: "Your piano picture is the biological one." Long-term memory lives in the couplings and is latent until a cue plays it **[established]** (Hebb 1949; engram reactivation, Josselyn & Frankland 2018; v15/OSCILLATORY_BIOLOGY.md §0). This chapter is about how the strings are tuned, and how the organism keeps a new tune off a string that already holds one.

## Strings, keys and answers

Each register is a string, and its tuning has two parts (explain.js, "The living piano"):

- the **key**, its couplings from the senses C[Hᵣ, P]: which cue plays it;
- the **answer**, its couplings to the mouth C[L, Hᵣ]: what it sounds.

Playing a key means presenting the pattern it answers best, the phases of the top singular vector of C[Hᵣ, P]. Keys are written by the canon's key writer: when a register accepts a presentation, its key rows become the normalized running mean of the settled hidden–sensory correlation, at row norm 1.2 (`_crm` in v15/physical_filing.py). Answers are written by EP (chapter 05).

How well a presentation u fits a key is its key match: the mean over the register's two units of |K u| / (‖K‖ ‖u‖), a normalized overlap between 0 and 1. With every key row at norm 1.2 and every presentation showing 11 sites, a bar on the match is a bar on the raw current the register's units receive: "familiar" is a physical current (Foundation/Rung0_Substrate/FamiliarityGate.lean).

The tune holds. When an old memory had disappeared, restoring only its registers' couplings brought it back to its post-learning level (0.87–1.00) in every arm tested. In the program's words: "The first memory is not forgotten. It is overwritten by collisions," a different song written into the same strings (DESIGN 11.22).

## Filing: which string takes a new note

Filing is routing plus isolation (v15/physical_filing.py). Isolation is the race at λ∗ = 4 (chapter 04). Routing adds a vigilance search to the race. If the winning register already holds a memory and its key does not match the cue well enough, it is quenched (μ lowered by 4) and the race runs again, up to 8 times; an unused winner accepts at once.

The bar has no clean value, and the reason is information, not tuning. A young key matches its own cue's next presentation at a median of 0.49, while other cues match at a median of 0.21 and reach 0.49–0.52 at their 99th percentile (DESIGN 11.19). The calibrated vigilance, 0.401, turns away a one-presentation key's own cue 21% of the time and lets a different cue into a mature register 6.9% of the time.

Three rules, each derived and tested in turn, answer that overlap from different sides:

- **Maturity.** After 8 presentations a register accepts only matches typical of its own cue: at least 0.583, the own-cue 5th percentile at 16 presentations. This kept the first memory through the second on every seed, dev and fresh (kept 0.79–1.09; DESIGN 11.24).
- **Merging duplicates.** A turned-away own presentation can end up in a spare register, a duplicate. In the gap between presentations, two registers whose keys overlap at 0.80 or more and whose answer bonds read the same action are merged; the survivor absorbs the other's count and key (DESIGN 11.31).
- **Stale eviction.** When a new cue finds no spare, the stalest young register, unused for at least max(8, twice the median recurrence interval), is freed. Mature registers are never evicted (DESIGN 11.31).

The last two fixed allocation: the median number of searches per run that ended with no register fell from 10.5 to 0.5. One failure remained. A new cue that happens to match a mature key above 0.583 is filed there, and one failed read can rewrite the consolidated memory in a single trial (DESIGN 11.31).

## The evidence gate

A consolidated memory should change only on repeated evidence (DESIGN 11.32; EvidenceGatedRevision.lean). When a mature register reads the wrong answer, the gate asks whether the cue looks like the memory's own:

- below the own-cue median match for the register's age (0.700 at 16 presentations), it is a **collision**: the key update is undone and the presentation is filed elsewhere, so nothing is overwritten;
- at or above it, it is **evidence** that the rule changed, and a reset-CUSUM accumulates it.

::: eq
S ← S + min( log(1/ε), log(1/α)/2 ),    α = 0.01,    revise when S ≥ log(1/α) ≈ 4.61
:::

Here ε is the register's own failure rate since maturity, a Laplace estimate, and any success resets S to 0. Capping each step at half the bar means at least two failures are needed to reopen a consolidated memory.

::: callout canon What the reset-CUSUM guarantees
EvidenceGatedRevision.lean proves that the statistic equals the step times the length of the current run of failures (`stat_eq_inc_mul_run`); that the gate is open exactly when that run reaches k = ⌈log(1/α)/step⌉ (`opens_iff_run`); that after a genuine rule change it opens within k trials (`liveness`); and that a stable memory failing at its base rate ε opens a given window with probability at most α (`gate_window_le_alpha`). Its scope is stated: ε is taken as known, while the organism uses an estimate, and the bounds hold per window.
:::

Try it.
- **A well-consolidated memory.** Press success twenty times, then failure twice: the gate opens on the second
  failure. Both steps are capped, because ε stays at or below 0.1.
- **A younger one.** Reset, press success ten times, then failure: now it takes three. Each failure raises ε and
  shrinks the next step (the d253 traces saw the same, DESIGN 11.36).
- **A stable memory.** Turn auto on with the failure rate at 0.05: S flickers and resets, and the gate almost never
  opens.
- **A register that never succeeded.** Reset, then press only failures. It reopens very slowly, because its ε is high
  from the start and S grows only like log(n + 1). In the organism the gate applies only to mature registers, with a
  history of successes.

The widget runs the canon's reset-CUSUM. Once open, the gate stays open, and every further failure of the run revises, until a success. The toggle switches to the standing organism's behaviour: FEMSG restarts S when the gate opens, so the next failure is held again. DESIGN 11.32 records this as a porting error, and it cost seed 107 its revision. FEMSG2 implements the canon.

::: widget cusum {}

## What the gate buys, and what it costs

In the supervised v0.15 suites, the standing organism with the gate kept the first memory through the second on 32 of 32 seeds, across dev, two fresh sets and a held-out set. The cost is revision: 19 of 32 (DESIGN 11.34). The cause is not the gate's statistics but the race of chapter 04: a refiled copy wins practice by incumbency while the old home keeps the test (DESIGN 11.35).

Under the Gate's reward-only protocol the tension sharpens. Without the gate the organism learned the second set on no seed: refiling a colliding cue into its own register is what lets reward learning allocate at all. With it, held failures write nothing, so a protected memory is never explored, and revision fails. "Under reward, protection and revision genuinely conflict" (DESIGN 11.40, d257).

::: callout bio Reconsolidation and a rising bar
Extinction writes a new competing memory rather than erasing the old one **[established]**. A retrieved memory is updated in place only when retrieval carries a prediction error **[supported]**. In BCM theory the threshold for modifying a synapse slides up with its history **[established as theory; supported]**. Put together, in the note's words: old traces are protected by default; an error with a good match updates the trace, an error with a poor match makes a new trace. The organism's split between collision and evidence is that rule **[mapping]** (OSCILLATORY_BIOLOGY.md Lessons 11 and 12).
:::

The standing organism's full name, lv-resC-cal-L4-MV583-FEMSG, records this history: the living substrate, routing by the race with isolation by competition, vigilance 0.401, λ = 4, maturity vigilance 0.583, then familiar-or-new filing, encoding mode, merging, stale eviction and the evidence gate.

## In the lab

The Piano view is this chapter. Each register is a string with a note: its key dial (which cue plays it), its answer dial (what it says), the answer's agreement with each action code, "Who plays it" (the key match of every cue, amber where cues were routed) and "How it was tuned" (its episodes). On the live organism, click a key to play it. In the Observatory, the Registers carved card counts the strings in use; pick a cue, use Revise the cue's rule, then teach it and watch the gate hold or open.
