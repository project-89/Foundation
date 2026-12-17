---
doc_id: foundation-viable-alternatives-protocol-001
version: 1.0.0
last_updated: 2026-12-17
status: preregistered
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
sync_notes: Local synthetic development audit. No shared registry edits.
---

# Can it pay to keep more than one connection available?

The earlier latch often let go after its alternatives had weakened.
Here the device gets a finite reserve. We will compare keeping both
alternatives available with strengthening the first partner, concentrating
on one rival, sharing equally and saving the same supply for later.

The test separates the availability of a good move from actually making
one. An outside observer will try every move only after the latch's own
history has been recorded. The device must recover what it spent.

## Technical Details & Receipts

### Boundary and budget

Local development panel following [reversible choice](../reversible-choice/README.md).
The [prior-art note](PRIOR_ART.md) records the evidence boundary. This is a
designed, driven oscillator system. No training, biological claim, action
forecast, imposed switching cue or access to future scores in the motor.
All arms have zero selection budget. The previous failures motivate the
settings. The same 216 rows form 36 dependent preparation blocks of 6
pin permutations. No population inference, no best-dose promotion and
no exclusions. Use the earlier preparation, latch, living phase and
CliffordCLR laws, constant pin challenge at first engagement, 48-unit
follow-up, and first-seat definition. Entry cannot be postponed by
the support policy. Only after entry does the reservoir become available.

Define stored coupling cost Eᵢ = b Kᵢ²/6, using the quadratic term in
the contact diagnostic. Use the following additive supply port.

```text
K̇ᵢ = (cᵢ R₀(Kᵢ) − Kᵢ/3)/2 + 3 Pᵢ/(b Kᵢ)
Ėᵢ = Pᵢ − Eᵢ/3 + b Kᵢ cᵢ R₀(Kᵢ)/6
Pᵢ = λ Eᵢ(0)/3 for the two originally unchosen tips, zero otherwise
```

For c = 0, λ = 1 holds the entry strength. Fraction λ leaves
E(t)/E(0) = λ + (1−λ) exp(−t/3) while funded and idle. The
[local proof](../../../Tools/StandbyPower.lean) also compares constant
allocations by their worst relative retention. This is an external
budget in model units. The quadratic account is neither a complete
energy law for the active motor nor a calibrated biochemical cost.
The port supports positive existing links. It cannot start one at zero.

The pool is fixed by information available at entry. It supplies
constant total power for 16 units, then runs dry. The duration brackets
the old median first departure among eventual switches. Primary λ = 1/4
targets approximately half the initial K for an idle link at 16.
Also report λ in {1/64, 1/16, 1}. Do not reallocate or refund if
a tip is chosen before the end. Charge the integral of *all* power
including support to the partner never selected.

### Free trajectories

The [supply code](../../../Tools/standby_power.py) splits each step into
half an exact supply-only update (add 3 Pᵢ dt / b to Kᵢ²), one simultaneous
midpoint step of the original coupled system, and another half supply.
Primary dt=.025, preparation through endpoint. Save sampled states,
allocated power, actual spend and the full seat transition log.

At every dose compare the following equal-work policies.

- `rivals` divides the pool between both original rivals in proportion
  to their initial stored cost.
- `incumbent` gives the pool to the original contact.
- `uniform` gives all three equal power.
- `one_plus`, `one_minus` each support only one rival, cyclically indexed.
- `late` supports both rivals from 8 to 24, with the same power and total
  cost. Others start at 0.

Unfunded controls are `passive` (the old free swivel), `stay` (keep the
first seat), `delayed_motion` (prevent angular movement until 16 while
everything else evolves) and `frozen` (freeze all couplings after entry
only). At primary dose also run `instant`, both rivals supported with
immediate reaction sensing instead of the lag. A frozen control has
no funding as strengths cannot change. Compare the two living unfunded
baselines and available frozen trajectories against the earlier archive.

### Price, action and separate opportunity test

Seal all motions at both resolutions before scoring or forcing alternatives.
Use the [previous anchor](../reversible-choice/alternatives.json.gz)
on its own grid and the previous contact diagnostic F, pre-approach capital
C₀, and fixed scale Fscale. A stable final seat requires uninterrupted contact
over the last 4 units on the sampled grid. Evaluate every row. The primary
margin is the minimum of the following four quantities at 48.

```text
(C − C₀)/C₀, (C − C_anchor)/C₀, (C − C_at_24)/C₀,
(F − F_anchor − price × spent)/Fscale
```

A recovery needs stability and a margin >1e−9. Price 1 debits the external
reserve from contact headroom. The terminal F already includes the
existing quadratic penalty on the final strengths. The debit measures
cumulative supply, which can exceed the remaining storage. There is
no identified exchange rate between physical work and C. Report price
0 and .25 separately, and a harsher check subtracting spent/Fscale
from the entire gross minimum. All-row mean margins include unsettled
cases. Split paid recoveries by changed and unchanged pins.

As a separate diagnostic, hold the first tip until t = 4 or 16 and
fund **only until t**. On this history both rivals have exactly zero
contact and contribute no torque. Their funded strengths follow the
analytic idle solution. The rest of the state follows the original
fixed trajectory. The evaluator then clamps each tip in turn **with
no further support** and integrates to common absolute time 48. Each
branch pays for both rivals for the full elapsed time. A useful
alternative has margin above zero, the supported incumbent and staying
without support by >1e−9. Count rows with at least one and with both.
This is an oracle measure of availability. No forced path is credited
as an autonomous decision.

### Independent primary gates

- Availability and affordability separately require at least 12 more
  rows with a useful alternative than the unfunded probe at **both**
  delays. Availability uses price 0 and affordability price 1.
- A realized win requires strictly more paid recoveries **and** a higher
  mean paid margin by >1e−6 on all rows. Net benefit needs wins over
  passive, stay and delayed motion. Allocation advantage requires wins
  over all 5 equal-work allocation controls. Memory advantage requires
  a win over immediate sensing. Useful switching requires ≥5% of all
  rows to switch stably and clear the paid recovery hurdles.

No aggregate pass. Report losses and all nulls. Halve the step for
primary-dose free arms plus unfunded living controls and probes at
λ in {0,1/4,1}. Compare the adaptive energy-coordinate solver on
the primary entry states for rivals, incumbent and late support at
16, 24 and 48. Report errors and endpoint identity differences.
Preserve any unresolved numerical sensitivity. Verify source and
outcome digests, reconstruct totals and compare two clean runs
byte for byte. The only checks before the source lock use fabricated
off-panel fixtures.
