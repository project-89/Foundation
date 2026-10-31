I'll think through this carefully from the physics of the system before writing.

---

**1. Is the diagnosis right?**

Yes, and it's tighter than stated. The cascade is a positive-feedback loop with gain > 1. One stolen failure drops c by ~0.3h; two or three take c below 0.4, switching on avoidance against *the slot's own correct action*. The next own-class trial now faces both a weakened answer (protection cutting) and active repulsion from the right action. That trial fails, c drops further, and the loop sustains at 40–48% because each own-class failure refreshes the very state that caused it. The 3–6× ratio is the loop's transient gain; the 40–48% floor is its fixed point (avoidance + protection together give roughly coin-flip accuracy on 4 actions, consistent with 40–48%).

One thing the diagnosis underweights: the **row is also being damaged**. Each failure drives a delta-rule update on the row weights using the current bell reading. When a stolen win happens, the wrong slot's row gets a negative update against the *other class's* reading — but that reading shares components with its own class (shared fillers, shared slow bells). So the row partially unlearns its own context discrimination. This explains why the dips are *routing* errors even after confidence recovers: the row separation (0.6–1.0 between classes) has been eroded by a few misattributed updates, and it takes many correct trials to rebuild.

**2. Physical credit rule**

The root problem: a scalar reward can't distinguish which coupling failed. But the system already computes a quantity that separates them — the winner's **row gain** g relative to the runner-up's g*. This is a measured, physical quantity (the race's margin).

Rule: define routing certainty ρ = (g − g*) / (g + g*), clipped to [0, 1]. On failure:
- Charge the **answer** (confidence, protection, avoidance) with weight ρ.
- Charge the **row** (delta-rule update on row weights) with weight (1 − ρ).

When ρ ≈ 1 the slot dominated the race — it was confident it was in the right place, so the answer was wrong. When ρ ≈ 0 the slot barely won — routing was the error. This is already a departure-from-equilibrium quantity: the race is a driven WTA, and the margin measures how far from the bifurcation point the outcome sat.

Concretely, replace the confidence update on failure with:

    c ← c − ρ · 0.3h · c

and gate avoidance/protection by ρ > 0.5 rather than c < 0.4 alone. The row's delta-rule step becomes (1 − ρ) · 0.5 on failures (unchanged on rewards). A stolen win has ρ small (the wrong slot barely beat the right owner), so the answer is barely touched and the row gets the full corrective update. A genuine wrong answer in the right place has ρ ≈ 1, so revision proceeds at full speed.

This is cleaner than the place judge because it uses a single scalar already computed in the race dynamics, not a learned prototype that must converge.

**3. Confidence on several clocks**

Fusi cascades protect against transient noise by requiring sustained evidence to flip a slow bit. Applied here, 2–3 stolen failures crash the fast clock but leave the slow one intact, so protection/avoidance never switch on.

What it breaks: **revision latency scales as 1/rate of the slowest clock**. At rate 0.03, a genuine rule change needs ~30 consecutive failures to breach the slow unit. In a world with 8 classes, the changed class appears ~1/8 of trials, so ~240 presentations to open the gate — roughly 14 full trial blocks. During this time the slot confidently produces the old (now wrong) answer. For tasks where rules change on the timescale of the experiment, this is fatal.

It also creates a **false sense of resolution**: the fast clock recovers between stolen wins, so the organism appears confident even while the slow clock is being steadily eroded by a sequence of rare stolen wins. Eventually the slow clock breaches silently and catastrophically.

Better: the margin-gated credit (Q2) addresses the *cause* rather than adding thermal inertia to the *effect*. If you still want temporal smoothing, apply it only to the row-charged component of confidence (which is legitimately noisy) and leave the answer-charged component fast. One clock per credit channel, not one cascade for all.

**4. The echo**

27% of the pooled reading from a strike 17 back is large — it means the fast bells (e-fold 2–8) haven't decayed, and the divisive pool doesn't suppress them because *many slots were lit in between* keeping all bands active.

Physical mechanism: **post-decision depression**. After the target decision, the winning slot's bells receive a damping kick proportional to their current amplitude: b ← b · exp(−α) for a depression factor α ≈ 1. This is physically natural (an oscillator that radiates energy after being read, i.e., readout is not passive — it couples back). The context cue's strike at position 1 also gets depressed, but that's fine: the row has already been read. The depression selectively kills the *target-phase* component in the fast bells while leaving the slow bells (which carry the 17-step-old context) relatively untouched (they've already decayed past the depression threshold if you gate it on amplitude > baseline).

Critically, this doesn't discard information — it converts the bell's amplitude into a *phase shift* (the kicked oscillator rings down through a different trajectory). In worlds where the previous target matters, the row can learn to read that phase signature. Depression destroys the amplitude echo but preserves a phase trace.

**5. What we're not seeing**

The organism is encoding time purely in amplitude decay, but oscillators encode time natively in **phase**. The bell bank is 6 damped oscillators used as leaky integrators — you've thrown away the oscillator's best feature. If the bells were underdamped (Q > 1) at their respective frequencies, the context cue's strike would be recoverable 17 steps later by its *phase* at readout, not just its decayed amplitude. Phase discrimination gives O(1/Δω) temporal resolution versus amplitude's O(τ) — this is why cochlear mechanics outperforms envelope detectors. The 89% thermal noise in the reading may be telling you that the amplitude channel is at its physical limit; the phase channel is sitting unused.

Second: the shared mouth is a 4-dimensional bottleneck. Two slots' avoidance patterns can destructively interfere (one avoids action 2, another avoids action 3 — if both are lit, the mouth sees a garbled signal). Expanding to a higher-dimensional action space or making avoidance slot-local (only active when that slot wins the race, which it already is, but verify the implementation) would prevent cross-slot contamination.
