---
doc_id: foundation-partner-choice-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-capital-recovery-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, partner choice, noisy observation, coherence capital]
last_sync: 2026-12-16
sync_notes: Local oscillator study. No registry changes.
---

# Letting go and choosing a partner are separate problems

We asked whether watching the neighbors respond to a nudge could help
a system decide when to let go and which partner to choose.

**The forecast was useful for deciding when to open. The partner test
failed.** Nearly every good opening was spotted, and every recommended
opening paid off. But the strongest available contact always won whenever
an exchange was worthwhile. A rule that knew when to abstain could
therefore choose the right partner without projecting the future.

The nudge also changed which exchanges were possible. It was part of the
intervention as well as a source of information. The clearest next test
is to start with equally strong contacts and make the supports behind
them differ.

## Technical Details & Receipts

### Locked findings

The [protocol](protocol.md) defines the synthetic latch with a shared
hub and three competing tips. We used one in-place observation and
compared four choices from the resulting state. The actuator and the
candidate list were supplied. The predictor has the equations and clock
but estimates each tip's speed and pin from local angles. The primary
bounded noise is ±.001 rad. Forecasts use a coarser integration step.

- **Choice passed.** The forecast made 287/288 best decisions, including
  23/24 with profitable options and 12/12 with competing profitable
  options. No harmful openings. All 23 selections also beat undisturbed
  hold on both F and C. The sole miss (row 129, zero-based) had true
  score +0.004469 and projected score about −0.0091.
- **Opportunity failed.** Only 2/48 permutation groups lacked a common
  optimum (threshold 6). Every optimal opening used the largest b.
  The equal-strength portion produced no profitable branches. Neither
  the high overall accuracy nor the 12/12 score establishes partner choice.
- **Projection, information and feedback passed** on the defined regret
  comparisons. **Partner failed.** The strongest-contact rule with a
  perfect veto lost nothing. The projected C-only and F-only rules with
  that veto also lost nothing. These hindsight controls cannot be used
  prospectively. Exact observations missed 2 close calls. The difference
  from the 1 noisy miss is no evidence that noise helps.
- **Exchange passed.** All 36 positive openings had a weakened old link
  and a regrowing aligned replacement. All were below initial C at 2 and
  none were above initial C at 24. They passed the joint criterion at 48.
  The winning margin and largest viable endpoint C always agreed.
- **Absolute capital was usually lost.** Across the 23 recommended openings,
  C averaged 109.63% of its pre-probe value. Across all 288 choices,
  including 265 holds, the average was only 8.78%. In the held graph the
  inactive connections to the receiving hub decay, nearly disconnecting
  it and reducing feedback bandwidth. Hold's defined score of zero
  provides a relative reference. It cannot guarantee capital preservation.
- **Probe disturbance.** Initial F loss was 0.172697. With a nudge there
  were 24 opportunities versus 16 without. The best action changed in 8
  settings. The mean best-score change was +0.003216. This comparison
  holds duration fixed. It does not price the actuator or computation.

| Rule | Best overall | Best when possible | Best in competition | Profitable | Harmful | Mean regret |
|---|---:|---:|---:|---:|---:|---:|
| Living projection | 287 | 23 | 12 | 23 | 0 | 0.0000155 |
| Exact observations | 286 | 22 | 12 | 22 | 0 | 0.0000310 |
| Noisier observations | 285 | 21 | 12 | 21 | 0 | 0.0001636 |
| Buffered forecast | 279 | 15 | 12 | 15 | 0 | 0.0003943 |
| Uncalibrated | 264 | 0 | 0 | 0 | 0 | 0.0077093 |
| Shifted readings | 283 | 20 | 12 | 20 | 1 | 0.0006052 |
| Fixed bonds in forecast | 264 | 0 | 0 | 0 | 0 | 0.0077093 |
| Early projection | 264 | 0 | 0 | 0 | 0 | 0.0077093 |
| Linear trend | 252 | 18 | 12 | 18 | 30 | 0.0111902 |
| Keep | 264 | 0 | 0 | 0 | 0 | 0.0077093 |
| Hindsight, static inputs | 264 | 0 | 0 | 0 | 0 | 0.0077093 |
| Hindsight, unordered supports | 282 | 18 | 12 | 18 | 0 | 0.0003478 |
| Highest b | 24 | 24 | 12 | 24 | 264 | 0.6685634 |
| Highest b with veto | 288 | 24 | 12 | 24 | 0 | 0.0000000 |
| Fastest | 10 | 10 | 4 | 14 | 274 | 0.7302572 |
| Fastest with veto | 274 | 10 | 4 | 14 | 0 | 0.0035281 |
| Largest b v / (1+p) | 15 | 15 | 6 | 19 | 269 | 0.6680856 |
| Combined with veto | 279 | 15 | 6 | 19 | 0 | 0.0021977 |
| Final C | 24 | 24 | 12 | 24 | 264 | 0.6440398 |
| Final C with veto | 288 | 24 | 12 | 24 | 0 | 0.0000000 |
| Final F | 210 | 24 | 12 | 24 | 78 | 0.0517046 |
| Final F with veto | 288 | 24 | 12 | 24 | 0 | 0.0000000 |

Mean regret is the shortfall from the best minimum margin on the actual
living trajectories. Negative scores count as harmful even if some
individual components improved. Rows are a fixed grid with shared physics
and permutations, not independent biological samples.

### What the formal guarantees cover

The [proof handoff](laws.md) states the 15 general results and their
premises. At ±.001 radians there were no conflicts between the optimal
actions of worlds with overlapping sensor ranges on this grid. At ±.01
there were 400 conflicting pairs after 2 samples, 14 after 9, then 12
after 41 and 81. The largest deterministic two-world loss floor fell
from 0.246502 to 0.038191. Even randomizing has a floor of 0.019095 in
the last case. These are worst-case bounds over indistinguishable readings,
not observed uniform-noise frequencies.

The top projected lead exceeded twice the observed maximum error in 279
settings, a retrospective diagnostic. The 0.02 buffer was exceeded by
at least one forecast error in 53 settings. Its safety is not certified.
The mean absolute score error over openings was 0.006988 and the largest
was 0.206482. Projection magnifies some small errors.

### Verification

[Source lock](source.json) `df99be8e22306c86d7dfaa2596ec4dfdddfdee0a`.
Bundle `fd2e739510e45ca16624619eac605f028deccd7caf98043b1d15884148b0746d`.
[Observations](observations.json.gz), [sealed forecasts](forecasts.json.gz),
[active and quiet paths](paths.json.gz), [results](results.json) and
SHA-256 sidecars are retained. Two full runs at the lock matched byte
for byte. The independent integrator agreed within 1.29e−14. Halving
the step changed no winner or sign. Maximum score change was 0.02991.
The separate [recount](../../../Tools/check_partner_decisions.py) reconstructs
the primary choices from raw states and the canonical metric.

```sh
python Tools/partner_test.py
python Tools/partner_trial.py check docs/audits/partner-choice
python Tools/check_partner_decisions.py docs/audits/partner-choice
(cd docs/audits/partner-choice && shasum -a 256 -c ./*.sha256)
```

To reproduce the clean run use `python Tools/partner_trial.py run DIR`
at the source lock with two fresh ignored directories and compare them
with `diff -qr`. Python and package versions are in the manifest.
