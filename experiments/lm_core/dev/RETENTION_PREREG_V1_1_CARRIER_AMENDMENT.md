# RETENTION PREREG — v1.1 CARRIER AMENDMENT (2026-08-07)

Amends `RETENTION_PREREG_V1.md` (`ff08f5b`, blob `b15b12b3…`, ledger `LMEV-0005`) **by new commit**;
v1 is unchanged. v1 deliberately left carrier width, decode, and maintenance unpinned and was held
pending reconciliation of prior carrier evidence. That reconciliation has landed
(`dd851180`, 57-record ledger), so this amendment pins them **from bound evidence rather than from
memory**. Author `claude-fable`, session `20260807T231508Z-claude-fable-9735edea`.

**Nothing here grants credit.** Every ledger record cited below is `not_independently_validated` and
`not_integrated`, most at `demonstrated: source_reported`. They are **design inputs** — reasons to
choose this carrier — not evidence that RETENTION works. All 54 rungs remain open.

## A1 — THE CARRIER IS K (the couplings), NOT θ

`LMEV-0046` reports functional recall **0.755** and direct structural read **0.731** against
**chance 1/6 = 0.167** over six seeds, with K surviving a θ reset. The same record fixes the error
this program carried for weeks: **0.144 is the blind θ-snapshot arm, not the chance floor.**

So the carrier is the **coupling field K**, and the retention write is a write *into K*. This is a
selection on evidence, and it also inherits the earlier finding that a write which latches by
flooding ~88% of free degrees of freedom is an **actuator, not recall** — so §A3 bounds the write.

## A2 — THE DECODE IS K-NATIVE; θ-SNAPSHOT BECOMES A BUILT-IN NEGATIVE CONTROL

Two K-native reads are pinned, both already characterized in `LMEV-0046`:
- **R-FUNCTIONAL** — settle under K to completion (source-reported 0.755);
- **R-DIRECT** — a single matvec of K's action, no settling (source-reported 0.731).

And the decisive design consequence: **the θ-snapshot read is pinned as a NEGATIVE CONTROL with a
known expected value.** It is reported BLIND at 0.144 against chance 0.167 — *below* chance. A
control whose expected answer is known in advance is the strongest kind available: if the
θ-snapshot arm in this experiment recovers the target appreciably above 0.167, the read is not
carrier-native and the run is void regardless of what R-FUNCTIONAL and R-DIRECT report.

## A3 — WRITE BOUND (against the actuator confound)

The write may touch **at most 20% of free degrees of freedom**, recorded per run. A write exceeding
the bound aborts. Rationale: steer-integration latched all eight basins at arrival 1.000 while
writing ~88% of free DOF, and its cue-only write scored 0.125 — chance. Latching by flooding is not
retention; the bound is what makes the claim non-trivial.

## A4 — DELAY AND MAINTENANCE

- **Delay:** the v1 primary `D = 200` witnessed BODY steps stands; the eroding-delay regime is the
  stressor of record — `LMEV-0050` reports K value recall **0.859 across a 400-step eroding delay**,
  so the secondary sweep `D ∈ {50, 200, 800}` brackets it.
- **Maintenance rule (pinned):** a K-local consolidation applied on C2 during the delay, touching
  only the bonds written at seal time, magnitude and cadence recorded per run and frozen at build.
- **MAINTENANCE-OFF remains the load-bearing control**, unchanged from v1: if recovery with
  maintenance disabled equals recovery with it enabled at the same D, the carrier is a static store
  and RETENTION is a relabeling. Required direction: maintenance-off **degrades** recovery.

## A5 — CORRUPTION ABLATION (bar informed by precedent)

`LMEV-0051` reports a six-seed corruption test collapsing order 1.000 → 0.448–0.594 and content
0.859 → 0.135–0.203 when carriers or decoder outputs are corrupted. Accordingly: corrupting the
written K bonds must **collapse content recovery toward chance (0.167)**, not merely dent it. A
corruption that leaves recovery statistically unchanged fails the mechanism.

> Recorded caveat carried from `LMEV-0051`: its literal `SEVERANCE_CONFIRMED` boolean was **False**
> under the original criterion. The collapse magnitudes above are the reported effect; the boolean
> is not cited as a pass, and this amendment does not inherit that criterion.

## A6 — SEQUENCE-READ CONTROL

`LMEV-0050` composes two carriers — SU(2) order **1.000** alongside K content **0.859** — with
phase-only order and frame-only content controls near chance. RETENTION therefore adds a
**sequence-read control**: recovery of *order* must not be obtainable from the K-content carrier
alone. If order is recoverable without the order carrier, the two are not separable here and the
sequence claim is withdrawn for this experiment.

## A7 — WHAT THIS AMENDMENT DOES NOT DO

It does not import, promote, or validate any cited record; it does not claim the K-carrier result is
reproduced (it is `source_reported` and unvalidated); it fixes no rung. It pins design parameters so
the frozen v1 protocol can be built. **`LMEV-0055` warning honored:** "winding" is a vocabulary
collision across roots and is **not** used as a join key anywhere in this design.

## Gate

Diff check of this amendment, then runner construction to v1 + this amendment: causal read-parented
records, two-stage replay, resealed forgeries must fail, independent walker. Fresh seeds
`1618033`/`2718281`/`1414213` unchanged. Ceiling remains `development_demonstration`.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
