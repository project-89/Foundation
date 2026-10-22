# The self-moving organism

After the baseline audit, Michael set the goal plainly: "continuous thinking and computation through trajectories is the final goal, not small individual call response mechanisms" (v15/DESIGN.md 11.39). This chapter is about the first steps toward an organism whose state moves on by itself. It reports them as they came out: one real result, failures by declared rules, and a near miss.

## The diagnosis: it settles once

A panel of six models reviewed the organism from first principles (DESIGN 11.40). Their unanimous diagnosis: the organism is a gradient flow that settles once and is read out, and everything that needs the state to move (explore, revise, chain, think) was exported to the harness. One reviewer put it bluntly: "The harness is not scaffolding around the organism. It is the organism's cognition, and the physics is its lookup table." The audit showed the consequence. The organism holds both links of a chain, x → o and o → a, but x's own settle gives only what the first link gives, while the harness's hop chains at 0.61–0.98 (DESIGN 11.39).

Two of the panel's convergent proposals were canon-legal and unbuilt: a slow variable that makes settled states let go, and a sensorimotor loop closed inside the trajectory. Both had to respect the physics. P and L are never coupled, so the loop must be a drive, and EP must stay exact, so both mechanisms switch off during the learning windows (DESIGN 11.40).

## Adaptation: a settled state that tires

Each hidden unit carries a slow fatigue variable aᵢ (not its amplitude) that tracks its own power, and its excitability falls with it (`FatigueSubstrate` in v15/physical_filing.py):

::: eq
τₐ ȧᵢ = |wᵢ|² − aᵢ,    μᵢ → μᵢ − κ aᵢ
:::

An engaged register tires and lets go; a quiet one recovers. Part 1 of the derivation put this into the race of chapter 04 and asked how the incumbency margin r_hi, 1.35 without fatigue, changes after one practice episode and the gap, with τₐ = 10 tu (DESIGN 11.41):

| κ | 0.3 | 0.5 | 0.6 | 0.65 | 0.7 | 0.8 | 1.0 |
|---|---|---|---|---|---|---|---|
| r_hi | 1.35 | 1.19 | 1.08 | about 1.04 | 1.01 | 0.95 | 0.90 |

It is a fold, not a gradient. Below κ ≈ 0.3 nothing changes, because an engaged unit's amplitude is pinned by its own saturation (x grows only like h^{1/5}), so moderate fatigue barely weakens the inhibition it exerts. The useful window is 1.0 < r_hi ≤ 1.075: an engaged register still keeps a cue against an equal rival but yields to one at the canon's median old-home to copy key ratio, 1.08. Derived: κ∗ = 0.65. Above about 0.72 an engaged register loses to weaker rivals, and ordinary reads would break.

## The re-entrant beat

After every presentation's recall window, the cue clamp is released and the senses are driven by the mouth's own phases, at a relay gain, for a number of further steps of the same trajectory. The organism's answer is its mouth after the beat (`_SelfMoving`; DESIGN 11.41). This makes the canon's two-beat read (DESIGN 8.6; StoreIndexRead.lean, `reentrantRead_of_hop`, in which a chained cue gets the read of its outcome pattern) a continuous physical event, with no decision and no second presentation by the harness.

## What happened

Part 2 tested both on held-out seeds, with rules declared before the numbers (DESIGN 11.41). With the mechanisms off, chain direct was 0.03–0.52, and the reads of the two memory sets were 0.981 and 0.681.

- **The beat chains.** At gain 4 and 800 steps, chain direct reached 0.41–0.81 and met the R6-style bar on 5 of 8 seeds, with no harness copy and no second presentation: the first physical chaining in v0.15. But ordinary reads fell (first set −0.100, second set −0.188), and the rule asked for 6 of 8 within a read cost of 0.03. The beat as built has no way to stop: with the clamp released, a finished answer has nothing holding it.
- **Adaptation frees but does not explore.** At κ 0.6–0.7, 3 of 8 seeds revised, against 2 of 8 without it; the rule asked for two more. Under reward the evidence gate still writes nothing on held failures, so an old home that gets its trials back has nothing that makes it try another action.

Neither went to a test.

**The cue kept (DESIGN 11.42).** Keeping the clamp on and adding the relay to it was meant to leave ordinary answers alone while letting a chained outcome take over. The mean field held: at gains 4 and 6 nothing chains, chaining starts at gain 8 (above the clamp), and adaptation multiplies it from 1 to 5 of 8 seeds. But reads fell again (−0.082 and −0.164 at that setting). Above the clamp the relayed pattern replaces the cue on P, so the incumbent loses its own input and any rival can take the state. Chaining and stability trade along one axis, and no point on it has both. No setting qualified.

What the organism lacked was a way to tell a thought from a command. The mouth carries two kinds of content: a motor command, the action code MOUTH reads, and a predicted state, an outcome pattern o. The beat re-entered both. Biology re-enters only what it did not generate itself.

::: callout bio Reafference
The brain cancels the expected sensory consequence of its own command, so only news reaches perception: the reafference principle (von Holst & Mittelstaedt 1950; corollary discharge, Crapse & Sommer 2008) **[established]** (DESIGN 11.42).
:::

**The beat that cancels its commands (DESIGN 11.43).** The relay now carries the mouth's phasors minus their projection on the span of the action codes, every global rotation included. A committed answer re-enters nothing: a rotated code's residual is exactly zero. A predicted state re-enters almost whole: a random 16-site pattern keeps √(12/16) ≈ 0.87 of its norm. It is a fixed linear filter on the pathway, with no threshold, no decision and nothing learned. In the table, each cell gives the seeds that chain by the R6-style bar (of 8), then the change in the first and the second set's reads.

| cancelled beat | κ = 0 | κ = 0.65 |
|---|---|---|
| released, gain 4 | 2/8; −0.003, −0.016 | 5/8; −0.016, −0.043 |
| released, gain 8 | 6/8; +0.000, −0.034 | 7/8; −0.021, −0.075 |
| clamp kept, gain 4 or 8 | 0/8 | 0/8 |

No setting qualified. The nearest miss is released gain 8 without adaptation: chaining on 6 of 8 seeds with the first set's reads unchanged, but the second set's at −0.034 against a bar of −0.03. "The rule is not relaxed after the fact" (DESIGN 11.43).

Still, cancellation removed most of the read cost: the second set's loss was −0.19 under the uncancelled beat that chained and is −0.034 under the cancelled one. What remains sits where it was predicted: the second set is learned only to 0.68, so its uncertain reads are off-code and their residual re-enters. With the clamp kept, the cancelled beat never chains, so the kept beat's earlier chaining had needed the motor component to disrupt the incumbent. Releasing the clamp is what lets a thought take the senses. Adaptation again trades reads for chaining.

**The diagnostic (DESIGN 11.43, run).** Which second-set reads does the cancelled beat change? Of 1152, it changed 51:
- 44 sat in the lowest third of MOUTH's margin before the beat, 6 in the middle third, 1 in the top.
- It broke 32 correct reads and fixed 1.

Re-entering an uncertain answer's residual injects noise, not a thought. A residual carries information only when the
mouth holds a stored pattern that some key recognizes, as o is in the chain world.

**A static check (DESIGN 11.44).** Could the cue's clamp fade to a fraction instead of vanishing, so a stored pattern
takes over but an unstructured residual cannot? In steady drive ratios, no. The clamp level trades takeover against
false displacement smoothly and opens no gap. The separation that exists is in the relayed pattern itself: a stored
pattern drives its register about twice as hard as noise drives the best random one. The check's absolute numbers
overpredict displacement badly (80% against the 11.5% observed), so it decides only direction.

## What remains open

- What the relay carries matters more than how far the clamp yields. A stage that completes stored patterns and
  rejects unstructured ones would act on that: in biology, autoassociative completion on the re-entrant path. This
  is a new mechanism, not yet built (DESIGN 11.44).
- Fresh held-out seeds for any further mechanism: seeds 201–208 have now chosen among four mechanism families (DESIGN 11.43).
- Revision under reward needs a settled memory that loosens under repeated failure, by fatigue or by error as a local temperature, without being thrown open to every collision (DESIGN 11.40, d257).
- Growth: 16 registers are not enough for a life whose chain phase needs 20 cues (DESIGN 11.39).
- Working memory as active refresh rather than passive ringing (chapter 08, Lesson 5).

## In the lab

In the Observatory, grow a FEMSGH organism (A new organism, variant FEMSGH; the chain world is a good choice) to enable the Self-moving (11.41–11.43) controls: Adaptation κ, Relay gain, Beat length, and the clamp kept and cancel motor switches. The timeline shows the beat as its own phase, right after recall.

The Runs view holds two recordings of seed 191's chain organisms:
- the plain organism, a bit-for-bit re-live of d256;
- the same organisms with the cancelled beat on from birth (gain 8, 800 steps). It is a recording, not a test.

Compare them and watch what the beat does to a newborn. Its answers are all uncertain, the beat relays their residual,
and the post-beat action, the one rewarded or not, is close to random. B' training reward stays at 0.33–0.41 against
0.55–0.96 without the beat, and chaining is worse, not better: 0.35 against 0.66 (DESIGN 11.45).

The copies of 11.41–11.43, with the beat added after training, had hidden this. The lesson is the program's standing
rule: judge a mechanism on the whole organism, lived from birth. The Experiments view has 11.41–11.45 in full.
