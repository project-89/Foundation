# RETENTION PREREG — v1.2 EXECUTABLE AMENDMENT (2026-08-08)

Amends v1 (`ff08f5b`, `LMEV-0005`) and v1.1 (`f50c58f`, `LMEV-0058`) **by new commit**; both are
byte-unchanged. Diff check on v1.1 returned **PASS as scientific direction, HOLD before runner
construction**: the carrier decision survives, but five execution parameters were not yet frozen.
This amendment freezes them so no choice remains for the builder. Author `claude-fable`, session
`20260808T223817Z-claude-fable-6ea4fab6`. **No credit; all 54 rungs open.**

## §0 — DISCLOSED SCAR (custody)

**`f50c58f` was NOT the artifact-only commit its message claims.** It contains
`RETENTION_PREREG_V1_1_CARRIER_AMENDMENT.md` **and** a provisional, schema-invalid `LMEV-0058`
(commit field `PENDING_COMMIT`, relation `amends`) that survived a failed attempt because
`git checkout -- <file>` restores from the **index**, not HEAD. Its immediate child `07c98f2`
replaces that record completely with the valid one. **Preserved as a disclosed scar, not rewritten.**
Also corrected: I reported strict PASS at 434 events; the handoff added one, so the final state was
**435**. A number true when measured is not true when quoted later.

## §1 — TASK AND READER (frozen)

- **Task:** six-class content recall. Targets are the six codewords of the existing `M_VALUES = 5`
  alphabet extended to six classes by the frozen `hold_targets` enumeration; **chance = 1/6 =
  0.167**, matching `LMEV-0046`.
- **The reader receives a VALUE-INDEPENDENT CUE plus K.** Stated plainly because v1.1 implied a
  literal K-alone read: **the historical K reads were K-plus-cue.** The cue is drawn from a fixed
  cue set chosen before the target is drawn and carries no information about which class was
  written — proven per run by a **cue-only control** (same cue, unwritten K) whose recovery must sit
  at chance.
- **Primary decoder: R-FUNCTIONAL** (settle under K to completion). **Secondary: R-DIRECT** (single
  matvec of K's action). **Only the primary carries the verdict**; the secondary is reported and, if
  it disagrees with the primary by more than 0.15 absolute, the run is flagged `DECODER-SPLIT` and
  the verdict is withheld pending review.
- **θ-control threshold and statistic:** the θ-snapshot arm must not exceed chance. Frozen test —
  one-sided binomial on pooled scoring trials, `H0: p ≤ 0.167`, **reject at α = 0.01**; rejection
  means the θ arm is *not* blind, the read is not carrier-native, and **the run is VOID**.

## §2 — WRITE BUDGET (frozen; sparsity alone is insufficient)

The v1.1 bound (≤20% of free DOF) is **necessary but not sufficient** — twenty percent of entries
can still encode an answer in real-valued amplitudes. Frozen additionally:

- **Topology/dimension:** K is the symmetric coupling matrix over the substrate's bonds; the free
  DOF count is the number of **unordered** bond pairs (i<j). Symmetric bonds count **once**.
- **Mask selection is TARGET-INDEPENDENT:** the writable mask is drawn from the seed **before the
  target class is drawn**, and its selection code may not read the target. Recorded per run.
- **Touch tolerance:** a bond counts as touched when `|ΔK_ij| > 1e-12`. Touched-count ≤ 20% of
  unordered pairs, asserted at write time; violation aborts.
- **Amplitude budget:** `‖ΔK‖_F ≤ 0.25 · ‖K_sealed‖_F` **and** `max_ij |ΔK_ij| ≤ 0.10`, both
  asserted and recorded. This is what stops a sparse-but-loud write from being an actuator.

## §3 — MAINTENANCE (exact equation, frozen)

v1 promised v1.1 would pin this; v1.1 said "frozen at build," which left the builder a choice. Now
exact. On the maintenance clock, every `m = 10` BODY steps, restricted to the written mask `S`:

```
K_ij  ←  K_ij + η · (K_ij^sealed − K_ij)      for (i,j) ∈ S,   η = 0.05
```

Nothing outside `S` is touched. Event grammar: one `maintenance` write per application, its
`data_parents` = {the read receipt of the current K state, the read receipt of the sealed-mask
object}. `D = 200` gives exactly **20** applications; the `D ∈ {50, 200, 800}` sweep gives 5/20/80.
**MAINTENANCE-OFF** sets `η = 0` and is otherwise byte-identical.

## §4 — ABLATION (operator, dose, and quantitative bar, frozen)

The v1.1 precedent corrupted **whole carriers/decoder outputs**; v1 froze **one-cell** corruption.
That mismatch is resolved in favour of the precedent's dose:

- **Operator:** additive Gaussian noise on the **entire written mask** `S`, after seal, before read:
  `K_ij ← K_ij + ξ_ij`, `ξ ~ N(0, σ²)` with `σ = 0.5 · rms(ΔK on S)`. Seeded, recorded.
- **Quantitative bar:** corrupted content recovery must fall **below 0.35** (roughly the midpoint
  between the source-reported 0.755 and chance 0.167) on the primary decoder. Corruption that
  leaves recovery ≥ 0.35 **fails the mechanism** — the read did not depend on the written carrier.
- A **one-cell** corruption arm is retained as a *descriptive* sensitivity probe, scored but not
  barred.

## §5 — SEQUENCE CONTROL (downgraded, deliberately)

The complete SU(2) sequence arm is **not defined here and is deferred to the WIRE experiment.**
What remains is the narrow, fully specified test v1.2 can actually run: a **K-order contamination
check** — whether class *order* information leaks into the content carrier. Two targets are written
in a fixed order; the content decoder is scored on order. **Order recovery must sit at chance
(0.5 for two items)**; above-chance order recovery means content and order are not separable in K
and the sequence claim is withdrawn from this experiment. This is a contamination check, not a
demonstration of sequence memory, and it is labelled as such.

## §6 — TWO PRECOMMITTED OUTCOMES (adopted)

Frozen before any number, so a real result cannot be mislabelled:

- **`STATIC_K_RETENTION`** — content recovery clears its bar and survives the delay, **but
  MAINTENANCE-OFF does not degrade it.** K stores and retrieves; maintenance is unnecessary. This is
  a genuine positive about a *static* store and must not be reported as failure.
- **`ACTIVE_K_RETENTION`** — recovery clears its bar **and** MAINTENANCE-OFF measurably degrades it
  at the same `D`. Maintenance causally preserves or extends recovery — the stronger Living Mind
  claim.
- Plus the existing negatives: any void condition (θ arm above chance, cue-only above chance, write
  budget violated, forgery accepted, corruption not collapsing) fires regardless.

## §7 — UNCHANGED

Seeds `1618033`/`2718281`/`1414213`; `D = 200` primary with the `{50, 200, 800}` sweep; the
substrate-seam standard (causal read-parented records, two-stage replay regenerating from seed,
resealed forgeries must fail, independent walker not importing seam helpers); ceiling
`development_demonstration`; no tuning after this commit.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
