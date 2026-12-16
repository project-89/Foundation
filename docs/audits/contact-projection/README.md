---
doc_id: foundation-contact-projection-001
version: 1.0.0
last_updated: 2026-12-16
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-port-return-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, projection, contact exchange, coherence capital]
last_sync: 2026-12-16
sync_notes: Local mechanism study and deterministic replay. No registry changes.
---

# When is it worth letting go?

We asked whether a small nudge could tell us when opening a settled contact
would allow a better one to form. Both the opening and the alternatives were
provided. The question was whether we could choose between them ahead of time.

**The forecast got the mechanical choices right. The stronger claim about
coherence capital is still open.** The earliest motion looked the same in
paired settings. When the neighboring patch turned soon enough, its new
contact could strengthen as the old one faded. When the patch turned too
slowly, the weak connection faded before it could help.

A better choice can still leave the whole system below where it began. The
old arrangement also lost connections as time passed. Beating that fading
alternative was easier than setting a new high. Some successful exchanges
eventually crossed the starting level. We had only forecast as far as the
earlier checkpoint. The next test is to predict **which** exchanges will
cross that level, using fresh settings and a longer forecast.

## Technical Details & Receipts

This is a synthetic latch and coupled-oscillator study. It tests a supplied
branch calculation. It establishes neither spontaneous planning nor protein
folding. The [protocol](protocol.md) defines both scores and all gates. The
[previous study](../port-return/README.md) motivated the costly intervention.

### Decisions at the locked horizon

All 5 preregistered gates passed on 108 settings (54 matched pairs).
The canonical gate grades relative choices. **Zero releases satisfied the
stronger joint growth criterion at time 24.** This finite grid has no
sampling-based inference. An opening cost 1.573116 in F, negative living
contact free energy. The actuator supplied that jump. Every trajectory
continued to ascend in F between interventions. The held alternative
continued evolving too. Release beat its own pre-jump F in 96 settings
but beat holding in only 17. Of 31 exchanges meeting the locked physical
criterion, 17 paid off. All 17 had already given up most of the old bond
(K from 2.2 to 0.03996), while the main new bond was regrowing.

| Forecast or policy for F | Correct / 108 | Harmful releases | Missed gains | Mean regret |
|---|---:|---:|---:|---:|
| Evolving bonds on each projected branch | 108 | 0 | 0 | 0 |
| Same with 6-decimal observations | 102 | 0 | 6 | 0.005886 |
| Same with matched late readings swapped | 74 | 17 | 17 | 0.049143 |
| Same with identical prefix swapped | 108 | 0 | 0 | 0 |
| No calibrated support | 83 | 16 | 9 | 0.031166 |
| Fixed bonds in projection | 86 | 19 | 3 | 0.025360 |
| Hold bond schedule on both paths | 91 | 0 | 17 | 0.023440 |
| Immediate, or always hold | 91 | 0 | 17 | 0.023440 |
| Forecast to time 2 | 92 | 1 | 15 | 0.019010 |
| Always release | 17 | 91 | 0 | 0.132250 |
| Best hindsight with b, seed, pin | 91 | 8 | 9 | 0.019060 |
| Best hindsight with pin, speed | 93 | 8 | 7 | 0.018992 |

Regret is the mean forgone advantage on the same living outcomes. Forecast
depths 0, 1, 2, 4, 8, 12, 16, 24 yielded 91, 91, 92, 95, 98, 103, 104,
108 correct. Mean absolute advantage error was 0.001950 at 24. All 17
opposite-winner pairs were called correctly on both sides. All 17 selected
releases still beat hold and qualified as exchanges at 48. Another 3 first
won at the later checkpoint of the two. No later outcome changed a decision.

The probe gives four local samples on a separate perturbed copy. Inversion
uses a known model family and clock. Maximum speed and pin errors were
5.61e−15 and 6.03e−9. Rounding raised them to 0.000296 and 1.97, with
54 pin estimates at a clip boundary. Exact sensing matters. The hindsight
controls cannot rule out a shortcut combining all inputs. We did not
account for the computation cost or the work of a physical actuator.

### Coherence capital is a different objective

The [canonical code](../../../experiments/lm_core/nursery_gate_v0/v03/canon_metrics.py)
uses C = Iφ · ρ. C is a diagnostic on the structural graph, including
dormant contacts. F drives the dynamics. The imposed jump **raised** C
instantaneously in all 108 worlds because of the phase convention, even
as it lowered F. At time 2 every release was below pre-jump C. This is
a later recovery test, not monotone ascent or an immediate capital tax.

At 24, 57 releases beat holding on C. The projection optimized for C got
107/108 right (1 missed, 0 harmful) with regret 3.84e−7, compared with
0.000564 and 0.000181 for the restricted hindsight rules, 0.071861 for
holding, 0.000652 for releasing. The F and C winners agreed on 68/108.
All 17 F wins also beat hold on C. The other 40 C wins lost on F.

Across the 17 selected releases, mean C was 0.41637 before opening,
0.22850 at 2, 0.29518 at 24 and 0.34204 at 48. Mean hold C at 24 was
only 0.00727. Its unused links decay, reducing the feedback bandwidth.
The old anchor and turned latch point almost opposite each other. Mean
phase alignment fell from 0.70711 to 0.49998 at 24. Recovering the
original C therefore required roughly 1.414 times the original ρ.
All 17 improved C from 2 to 24 and again from 24 to 48. **6/17**
exceeded pre-jump C at 48 (pairs 24, 26, 42, 43, 44, 45, faster member).
This last comparison is exploratory. No C forecast at 48 was sealed.

For an illustrative case chosen after grading, pair 43 has b = 3, seed =
1.4 and pin = 0.03. At speed 0.4 the F advantage first turned positive
at integer sample 12 and reached +0.22400 at 24 (forecast +0.21320).
At speed 0.04 the outcome was −0.16152 (forecast −0.16142). The main
new K reached 1.67418 vs 0.05754. Faster-side C went from 0.40051 before
opening to 0.22074 at 2, 0.31020 at 24 and 0.40718 at 48.

### Verification

- Clean source lock `ef0adaefb8cfc43123119d9b9a60b2ff36ece4a3`.
  [Manifest](source.json) bundle `70417a8a98940df92ab3b5765ee33231dd963827587f0560b14fe84c450e5003`.
- [Readings](readings.json.gz), [sealed forecasts](forecasts.json.gz),
  [both trajectories](paths.json.gz), [all grades](results.json) and
  [independent reconstruction](verification.json) include SHA-256 sidecars.
  Forecast digest `6a57de3bd115ada84e0e1550c2692fb1f1aabb29973b15e58ead5e0706705c1d`.
- Two full clean runs were byte-identical. The independent implementation
  agreed within 1.16e−14 on all sampled states and F. Halving the step
  changed no F winner at either checkpoint (max advantage changes 0.00251
  and 0.01085, rounded up). No shared Lean claims or registry changes.
- Check the retained data from the worktree root. For a clean repeat at
  the source lock, use two new ignored destinations, run
  `python Tools/recombination_study.py run DIR` for each and compare
  them with `diff -qr`. Versions are pinned in the manifest.

```sh
python Tools/recombination_gradient_test.py
python Tools/recombination_study.py check docs/audits/contact-projection
(cd docs/audits/contact-projection && shasum -a 256 -c ./*.sha256)
```
