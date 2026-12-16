---
doc_id: foundation-capital-recovery-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-contact-projection-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, projection, contact exchange, coherence capital]
last_sync: 2026-12-16
sync_notes: Prospective numerical extension and independent recount. No registry changes.
---

# Can a forecast see past the loss of a good contact?

We asked whether a brief nudge could tell us when to let go, give a new
partner time to turn, and come back stronger than we started.

**In this small model the longer forecast worked, with a catch.** It found
nearly every exchange that paid off. Every exchange it recommended passed
the test. But rounding the measurements made it miss many good openings.

Early on, even the eventual winners looked bad. The old link weakened while
the new one was still trying to line up. When the neighbor turned in time,
the new connection strengthened and helped the neighbor turn further.
When it was slow, the weak connection faded. Simply extending the early
trend often mistook a temporary rebound for lasting growth.

We supplied the options and the push that opened the contact. The model
shows what a forecast can do when those choices are available. The next
test is whether a short, noisy observation can support a choice among
several possible new partners without a separate copy to probe.

## Technical Details & Receipts

### Primary result

The [earlier grid](../contact-projection/README.md) yielded 0/108 releases
above the starting coherence capital at time 24. Later recoveries at 48 were
exploratory. We kept that result and [locked a fresh test](protocol.md)
at time 48. All four input axes changed. This is a deterministic test of a
known mechanism on a finite grid. There is no sample of physical proteins.

**14/144 releases recovered. The forecast identified 13, missed 1 and
made 0 false calls.** All 14 had verified physical exchanges. All 14
opposite-outcome pairs had the same initial loss and same hold path within
the pair. Only the remote mobility changed. Both choices were right in
13/14 such pairs. The faster member won in those 14. Choosing the faster
member of every pair would have added 58 false calls.

A recovery required a dip in canonical C at 2, then C at 48 above the
pre-action level, release at 24 and hold at 48. Negative contact free energy
F also had to beat hold at 48. Neither score alone guaranteed all of this by
definition. On this grid absolute C growth picked precisely the same 14
settings. Relative C beat hold in 128 and F beat hold in 51. Holding keeps
the old contact strong while unused connections fade. This makes beating
hold on C particularly easy.

| Policy evaluated on the same living outcomes | Hits | False calls | Misses | Correct / 144 |
|---|---:|---:|---:|---:|
| Project both evolving branches to 48 | 13 | 0 | 1 | 143 |
| Same with readings at 6 decimals | 8 | 0 | 6 | 138 |
| Fixed K during projection | 0 | 0 | 14 | 130 |
| Uncalibrated support | 0 | 0 | 14 | 130 |
| Swap returning readings within pairs | 0 | 13 | 14 | 117 |
| Stop the joint forecast at 24 | 0 | 0 | 14 | 130 |
| Extrapolate the 12–24 trend to 48 | 9 | 26 | 5 | 113 |
| Project F only to 24 | 10 | 26 | 4 | 114 |
| Project F only to 48 | 14 | 35 | 0 | 109 |
| Always keep | 0 | 0 | 14 | 130 |
| Always open | 14 | 130 | 0 | 14 |

Opportunity, discrimination, benefit and feedback gates passed. **Rounded
precision sensitivity failed.** Precision stayed at 100% but recall dropped
from 92.9% to 57.1%, below the 75% requirement. Recovering pin stiffness
depends on small differences between local velocities. Rounding pushed 36
pin estimates to a clip boundary. Maximum absolute pin error reached 1.985.
In all 6 rounded misses the inferred pin was stronger than the true one.
This tests rounding only. It gives no general tolerance to sensor noise.

### What the extra time revealed

The gate ensures a mechanical loss at opening (ΔF = −1.573116). The
imposed jump initially *raises* C in all 144 cases under the chosen phase
mapping. All 144 were below starting C by time 2, and all were still below at
24. In 4/14 successes F was still behind hold at 24. The long forecast
spotted 3 of these 4. The C dip comes during motion, after the jump.

Across the 14 recoveries, mean C went from 0.34403 before intervention to
0.19129 at 2, 0.15118 at 12, 0.24695 at 24 and 0.39487 at 48. Median net
gain was 0.05002 (range 0.00695 to 0.10356). Mean main replacement K rose
from 0.88016 at 2 to 2.02914 at 48 as old K fell from 2.2 to 0.000726.
Mean global phase alignment fell from 0.70711 to 0.49998. The increase
in mean coupling density from 0.48653 to 0.78978 more than offset that
loss. Mean feedback bandwidth rose from 0.11150 to 0.17754. This uses
the existing [C = Iφ · ρ implementation](../../../experiments/lm_core/nursery_gate_v0/v03/canon_metrics.py)
with fixed structural edges including dormant ones. The dynamics ascend F.
The observed C behavior depends on the phase and edge mapping.

Illustrations chosen after grading, all on the faster side of each pair.

- **Pair 26, a delayed recovery.** C started at 0.27354. At 24 it was
  0.15422 and ΔF versus hold was −0.05427. At 48 it reached 0.32528 and
  ΔF was +0.17610. Projection gave C = 0.32023. Straight extrapolation
  gave 0.24800. The slow twin reached approximately 0.00007.
- **Pair 49, the sole miss.** C started at 0.35336. The projected endpoint
  was 0.33782 and the actual endpoint was 0.36031. The first post-dip
  integer sample above the starting value was 48. Forecast C at 48 was
  low in all 144 settings, by 0.004013 on average and up to 0.11571.
  No correction was fitted.
- **Pair 12, a tempting rebound.** F beat hold by 0.12471. Straight
  extrapolation put C at 120.7% of its initial value. The full forecast
  put it at 90.1%, close to the observed 90.3%.

The controls test a specific calculation, not the necessity of simulation.
Simpler combinations of the inputs remain possible. The model supplies
the branch point, activation energy, a calibrated probe on a separate copy,
a known law and a finite horizon. No autonomous planning, physical cost
of probing, or optimality over other actions has been established.

### Reproduction and checks

- Clean lock `70b8e6441e131c4cdb3d8796570223ae0d51eb7d`.
  [Source bundle](source.json) `a8d77e409c2683bc723baf6cd144ce4471188b9eb5cef831b46a18ad8c84c606`.
- [Readings](readings.json.gz), [forecasts sealed before either continuation](forecast.json.gz),
  [both paths](paths.json.gz) and [all results](results.json) have SHA-256 sidecars.
  Forecast digest `0052ac1e24f3ad7327f7268a2722896bace485381b092a72c7347331aabc8f4e`.
- Two clean runs were byte-identical. The alternate integrator agreed within
  8.11e−15. Halving the step changed net C by up to 0.010813 and flipped
  zero absolute, mechanical or joint labels. All post-jump F increments
  were positive. A separate [recount](../../../Tools/capital_recount.py)
  reconstructed C directly from both sets of saved states and confirmed
  the joint, early and trend counts. Foundation strict check passed on
  the source lock. No new Lean theorem or registry change.
- To reproduce at the clean lock, use two new ignored directories with
  `python Tools/capital_trial.py run DIR` and compare with `diff -qr`.
  Check the retained outputs from the worktree root as follows.

```sh
python Tools/capital_trial.py check docs/audits/capital-recovery
python Tools/capital_recount.py docs/audits/capital-recovery
(cd docs/audits/capital-recovery && shasum -a 256 -c ./*.sha256)
./foundationctl check --strict
```
