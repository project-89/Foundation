---
doc_id: foundation-viable-alternatives-001
version: 1.0.0
last_updated: 2026-12-17
status: recorded
author: Codex
contributors: []
parent_docs:
  - doc_id: foundation-reversible-choice-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, storage, allocation, oscillator, coherence capital]
last_sync: 2026-12-17
sync_notes: Local synthetic study. No registry changes.
---

# When is it worth keeping other choices open?

We asked whether a system could benefit by spending some of its limited
power on connections it had passed over. **It could keep useful choices
alive, but it never made a switch that paid for itself.** An outside
observer could sometimes steer it to a better outcome when we ignored
the cost of keeping those connections ready.

The problem starts before a switch. The latch can store strength in an
unused connection while feeling none of its pull. We let the alternatives
pull gently by giving them some of the current partner’s grip. That
changed which way the latch moved. It also weakened the current grip,
and the system still failed to find a profitable switch.

The next question is whether the shared motion of the system can carry
a cheap clue about which partner would help later. We should test whether
that clue predicts the better choice before the latch lets go, then
charge for reading it and rebuilding only the chosen connection.

## Technical Details & Receipts

### What the experiment can distinguish

This is a driven, synthetic oscillator with a movable latch and three partners.
It uses the same 216 cases as [reversible choice](../reversible-choice/README.md).
There are 36 starting preparations, each repeated across 6 permutations of
spring loads after engagement. Of the 216 cases, 36 keep the original loads.
These are paired development cases, with no independent test set or claim
about statistical prevalence. See the [locked protocol](protocol.md) and
[scope](PRIOR_ART.md).

We separated three questions.

- **Retention.** How much strength remains in an idle connection?
- **Availability.** If an outside evaluator forced a change, could either
  alternative improve the outcome enough to cover the power supplied to both?
- **Use.** Does the moving device actually choose a different partner and recover?

The living CliffordCLR law keeps evolving after contact. An external supply
adds power P to the storage account E = bK²/6. At zero alignment, E′ = P − E/3.
We set P = λ E(0)/3 for each original rival and fixed the total at entry.
The other funded arms redistribute exactly that budget. Support expires
after 16 time units, with no refund or reassignment. The primary λ = 1/4
retained 50.36% of idle **strength** at 16, versus 6.95% without supply.
Mean total draw was 0.95234 at this setting.

The [local Lean results](laws.md) give the exact cost of sustaining an idle
link continuously and the optimal fixed split for protecting the weaker
retained fraction. They leave the value of those links open.

### Opportunity under forced choices

We recorded the device's own motion before testing alternatives. A separate
evaluator held the first contact, funded both rivals only up to the test
time, then tried each of the three partners separately through time 48.
A useful alternative had to clear zero and beat both ways of staying,
with and without support. No forced outcome entered the moving device.

Each cell counts cases with at least one useful alternative out of 216.
Early and late tests are at 4 and 16 respectively. A quarter of the
supply price and a quarter of the supply rate are independent settings.

| Supply λ | Free early | Free late | Price .25 early | Price .25 late | Price 1 early | Price 1 late |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1/64 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1/16 | 0 | 0 | 0 | 0 | 0 | 0 |
| **1/4** | **8** | **0** | **8** | **0** | **0** | **0** |
| 1 | 37 | 28 | 2 | 0 | 0 | 0 |

At full supply and zero price, both alternatives were useful on 4 cases
at each delay. That is a genuine choice for the outside evaluator. It
does not show that the system forecast either outcome.

### What the device did on its own

A stable contact must persist for the last 4 time units. A recovery also
needs final coherence capital C above its pre-approach, anchor and time-24
levels, plus contact score F above the anchor after the charge. The
[score](../../../Tools/standby_results.py) takes the minimum normalized
margin across these four hurdles. The threshold is 1e−9. Means include
unsettled cases. Paid means use price 1. All funded arms below use λ = 1/4.

| Policy | Stable | Stable switches | Free recoveries | Price .25 | Price 1 | Mean paid margin |
|---|---:|---:|---:|---:|---:|---:|
| Hold first contact | 216 | 0 | 26 | 26 | 26 | -0.5701 |
| Free motion | 199 | 41 | 4 | 4 | 4 | -0.7610 |
| Hold until 16 | 199 | 41 | 4 | 4 | 4 | -0.7564 |
| Frozen strengths | 204 | 16 | 0 | 0 | 0 | -1.0456 |
| Fund both rivals | 199 | 41 | 4 | 0 | 0 | -0.9687 |
| Fund one, index +1 | 199 | 41 | 4 | 0 | 0 | -0.9708 |
| Fund one, index −1 | 199 | 41 | 4 | 0 | 0 | -0.9698 |
| Fund both later | 199 | 41 | 4 | 0 | 0 | -0.9601 |
| Fund first contact | 181 | 87 | 24 | 14 | 0 | -0.8069 |
| Fund all equally | 192 | 58 | 14 | 6 | 0 | -0.8846 |
| Both, immediate sensing | 196 | 38 | 4 | 0 | 0 | -0.9639 |

Keeping the first contact yielded 23 recoveries with changed loads and
3 with unchanged loads. The free device recovered in 4 changed-load cases. Funding both
rivals raised mean C/C₀ from 0.250 to 0.293 and raised the mean before
charging from −0.7610 to −0.7175. It still fell short of holding the
first contact. None of its switches recovered even before charging.
Across increasing supply levels the same policy recorded 4, 4, 4, 4
gross recoveries and 4, 0, 0, 0 paid recoveries. Charging the full
normalized expense against the entire minimum also gave zero primary
recoveries. No registered arm at any tested rate had a paid recovery
after a stable switch.

**All six primary criteria failed** on both grids. The availability and
affordability requirements each needed 12 additional cases at both delays.
The main policy did not beat any unfunded control, matched allocation
or immediate sensing under the joint recovery-count and mean-margin rule.
Paid switches fell short of 5%. The higher free counts at full supply
are a separate sensitivity result.

### Why storage alone could not guide a turn

In the [original geometry](../../../Tools/free_latch.py), the gate on
an unengaged tip is zero while the first contact is seated. Its strength
then enters neither the torque on that tip nor its alignment signal.
The [turning mechanism](../../../Tools/reversible_swivel.py) reads tip
deflections and their filtered loads. An increase in dormant strength
has no route to that signal while its gate stays shut.

The [post-run inspection](timing.json) found zero change in first exit
times and stable outcome codes for every rival-only allocation, including
delayed and one-sided funding, relative to unfunded motion with the same
sensor. The maximum sampled state difference through the first exit,
excluding the two rival strengths, was zero. Once the latch moves far
enough, a rival can exert force. The unchanged final choices on this
panel are empirical.

### Could better timing alone cover the cost?

This [exploratory calculation](../../../Tools/check_standby.py) holds the
first contact fixed and targets exactly the two stores used in each probe.
For nonnegative supply, extra storage at deadline D is the integral of
power weighted by exp(−(D−t)/3). This is no larger than the unweighted
bill. An arbitrarily short pulse just before D approaches that floor.
The floor divided by the constant-power bill is 3(1−exp(−D/3))/D.

| D | Smallest possible bill fraction | Largest potentially affordable fraction |
|---:|---:|---:|
| 4 | 0.55230 | 0.34704 |
| 16 | 0.18659 | 0.02980 |

The right column rounds an upper bound upward. It lets the evaluator
ignore the additional hurdle of beating supported staying. Even this
upper bound is smaller than the cheapest possible bill at price 1.
Timing alone cannot rescue **these same paired endpoints**. The argument
leaves room for other target strengths, asymmetric funding and a different
physical exchange rate. A unit of supply was charged against a unit
of contact headroom by convention. The model has a driven motor and
no calibrated conversion between supplied work and coherence capital.

### What changed when alternatives could pull?

The [supplement](shared-protocol.md) was designed after seeing the main
motion counts and locked separately. During the first 16 units, each tip
kept 75% of its original gate and received 12.5% from each other gate.
This preserves total gate width. Both torque and bond alignment use the
new gates. The current partner gives up some direct contact and the
model assigns no additional actuator charge. This tests a redistribution
with competing effects. It cannot isolate the effect of adding a rival's
pull while holding the current partner's grip fixed.

| Shared policy | Stable switches | Free recoveries | Paid recoveries | Mean paid margin | Changed codes vs original gates |
|---|---:|---:|---:|---:|---:|
| Unfunded | 5 | 0 | 0 | −0.8982 | 53 |
| Fund both rivals | 6 | 0 | 0 | −1.0380 | 52 |
| Fund first contact | 50 | 4 | 0 | −0.8940 | 57 |

The code is the final stable partner or zero if unsettled. With rival
funding fixed, sharing the contact changed which stable partner won in
21 cases, gained stability in 17 and lost it in 14. Stable switches fell
from 41 to 6. Sharing alone also changed 53 codes in the unfunded arm.

**Holding the shared geometry fixed** and adding rival funding changed
first departure times or departure status in 20 cases. It changed 5
final codes, all through settlement (1 gained, 4 lost). In every case
where both arms settled they chose the same partner. This holds on both
grids. The funding could now affect motion before a switch. We found
no evidence that it helped identify a better partner.

The [second proof](../../../Tools/SharedContact.lean) explains a constraint
on this approach. For two positive living links whose nonnegative gates
sum to at most 1 and bound alignment from above, without supplemental
power the product of strengths falls below its starting value times
exp(−T/12) for T > 0. Under these assumptions both cannot stay at
full strength simply by dividing the same contact. The theorem leaves
open whether a weaker signal can be informative.

### Next discriminating test

Use a prospective pair of challenges where the same initial local
strengths and reaction favor different eventual partners under a remote
change. Before release, read a weak response in the common mechanical
coordinates. Predict the sign of the later payoff difference. Compare
against the strongest contact, the softest spring and a shuffled signal.
Only the external evaluator should try every continuation. A useful
device must beat those controls and holding the first seat after
including sensing and selective reactivation costs. Neither internal
planning nor a mechanism of protein folding was established here.

### Reproduction and limits

- The primary design received one independent pre-run review with no
  blocking finding. [Off-panel checks](../../../Tools/test_standby.py)
  covered work, dormant flow, archived dynamics, pricing and independent
  endpoints. Available archived control states and events matched exactly.
- Halving the step from .025 to .0125 left the primary conclusions intact.
  One first-contact funding control on each experiment changed stability.
  In the main run, zero-based row 44 reached tip 2 at 44.425 versus
  44.000. With sharing, row 124 arrived at 44.025 versus 43.9375.
  Both straddled the four-unit stability rule, with unchanged endpoint
  partner and recovery counts. All other repeated arms had identical
  final codes across grids.
- An [adaptive energy-coordinate solver](../../../Tools/alternate_standby.py)
  used the main entry states for rival, first-contact and late support.
  Maximum absolute state discrepancy across times 16, 24 and 48 was
  0.0001854. There were zero endpoint seat differences. This check covers
  those arms from the same starts, excluding the independent re-preparation
  and the supplemental gates.
- Two clean runs at each source lock matched byte for byte. Source, raw
  states and outcomes each have SHA-256 sidecars. The [timing check](timing.json)
  was also recomputed twice. The numerical comparisons use Python 3.11.2,
  NumPy 2.3.5 and SciPy 1.17.0 with single-thread linear algebra.
- [Main lock](source.json) `835736753ca82e52486a81a1afc78583dc621313`.
  Bundle SHA-256 `42bf8c3dfac15f599ef945be9d407bc111e29fc97211109d0cd1baa408073885`.
  [Motions](motions.json.gz), [forced probes](probes.json.gz),
  [independent endpoints](adaptive.json.gz) and [results](results.json).
- [Supplement lock](shared-source.json) `08ab3d3a1a6731a5d011d320c8964e13bd4d89d0`.
  [Shared motions](shared-motions.json.gz) and [results](shared-results.json).
  The [proof handoff](laws.md) gives all theorem names, assumptions and
  axiom digests. Everything remains local to the Foundation experiment branch.

Run the following checks from the Foundation worktree root.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
D=docs/audits/viable-alternatives
(cd "$D" && shasum -a 256 -c ./*.sha256)
python Tools/test_standby.py
python Tools/standby_study.py check "$D"
python Tools/shared_swivel.py check "$D" "$D"
lake env lean -DwarningAsError=true Tools/StandbyPower.lean
lake env lean -DwarningAsError=true Tools/SharedContact.lean
./foundationctl check --strict
```

To isolate funding with shared geometry held fixed, the following prints
the counts of changed first exits, changed codes, and changed partners
among cases settled in both arms. Each grid gives 20, 5, 0.

```sh
D=docs/audits/viable-alternatives
python - "$D" <<'PY'
import gzip, json, sys
from pathlib import Path
d = Path(sys.argv[1])
shared = json.loads((d / "shared-results.json").read_bytes())
with gzip.open(d / "shared-motions.json.gz") as file:
    motions = json.load(file)
for grid in ("primary", "fine"):
    def first_exit(policy):
        out = [None] * len(motions["rows"])
        for tick, row, _ in motions[grid][policy]["events"]:
            if out[row] is None:
                out[row] = tick
        return out
    x, y = (shared[grid][p]["codes"] for p in ("passive", "rivals"))
    exits = zip(first_exit("passive"), first_exit("rivals"))
    print(grid, sum(i != j for i, j in exits),
          sum(i != j for i, j in zip(x, y)),
          sum(i != j and min(i, j) > 0 for i, j in zip(x, y)))
PY
```

For byte-exact replication use a clean checkout at each corresponding
source lock. Pass a fresh, ignored destination to
`python Tools/standby_study.py run NEW_MAIN` at the primary lock and
`python Tools/shared_swivel.py run NEW_MAIN NEW_SHARED` at the supplement
lock. Keep the first output directory available at the second lock.
Regenerate the diagnostic with
`python Tools/check_standby.py NEW_MAIN NEW_TIMING.json`. The source
records include the commit identifier.
