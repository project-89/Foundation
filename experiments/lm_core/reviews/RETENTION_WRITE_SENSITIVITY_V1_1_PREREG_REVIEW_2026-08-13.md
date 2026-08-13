# RETENTION write-sensitivity v1.1 — fresh preregistration review

**Verdict:** `FATAL`  
**Date:** 2026-08-13  
**Packet:** `LM-CORE-RIG`  
**Reviewer:** `fresh-lm-core-contract-referee` (`referee`)  
**Reviewer session:** `20260813T080137Z-fresh-lm-core-contract-referee-ba544fee`

This is a genuinely fresh, FATAL-capable, static review. The reviewer did not
author v1 or v1.1, build a runner, qualify an instrument, execute a scoring
seed, alter evidence, or grant RETENTION, claim, packet, capability,
integration, rung, or independent-validation credit. The Fable author session
`20260813T065701Z-claude-fable-872de313` remained active while this report was
prepared, but its exact write scope did not include this report or
`program/events`.

## Exact objects reviewed

| object | commit | Git blob | SHA-256 | bytes |
|---|---|---|---|---:|
| sensitivity v1 | `ef61719f08296471993f2ce0980319e67d9f61da` | `a591733efa6cf62134d71f64a2c2a9a37d936ae0` | `7bffbe8ed89dcdbcd756638e52b8f60454cd658d412bd2a0da9450fe2117f8ca` | 6,657 |
| v1 paired ledger at `LMEV-0069` | `c6e39848c707b98d6ef8128ac6d1c2436c7db083` | `f51db78604d96a992f7d2d7ec7b5817a64a2eee6` | `81339a4e6acc023ffe61dc175b10bd4f6e609516712a01a98d01358524aab245` | 282,452 |
| sensitivity v1.1 | `fe62bb2aebdd1b3abfde33afe39df83172cc5b87` | `c989314ee44795d63f1c1de22877775ffb0cda1b` | `0068a0b2d8f23f87434a586285236852d3e171cc2a0f8daabdca29f1e940013c` | 7,080 |
| v1.1 paired ledger at `LMEV-0070` | `7a37b71ee957d9b4954112fc85a4734a0f2512ef` | `162c32b9ebccb25d6461a95f24e52fceb08484ad` | `fb79417653d0220b68b4e18586dfe3c02285f5b6c5429a2d08581cc3d9b1256a` | 285,477 |

The artifact lineage is strict: v1 is an ancestor of v1.1; v1.1 is an
ancestor of its paired ledger tip; and v1 is byte-identical at the v1.1
commit. This report's branch contains a true two-parent merge with repaired
control-plane ancestry. That merge does not alter any of the four bound
objects above and does not move the Fable branch.

The review also read the frozen source chain that v1.1 purports to qualify:

- original localization preregistration at `e3b2b980aaedb766343d07ea78f0514fc2058c18`,
  blob `b0fd8898347b9c42785a2eebaaa1dfcb32390273`, SHA-256
  `4f04fce82d1a9e7de0f87c167e5fdd1bb017944235eef516e1ea365e5f540150`;
- localization amendment at `c2c61cb1e57e968c37e8dc00e73cb675e71bebde`,
  blob `b5a76c89f7e4b931fa4cdcfe05327ff03dec2842`, SHA-256
  `26694f2b83a0e1e4cfc9af3d97fea8dbef707bd05f5bed1aba7b76eee545dca9`;
- result at `24e1b9d1992ad9600fb5879a793fbff971a90f06`, blob
  `1d3b66e8e3c9f7058359a0a246de7f9c453976af`, SHA-256
  `1ea05878185a621da004ef94f12c7e843fc9312accfad45a62299add650553e2`;
- independent result review at
  `bac9a2067b8b0325cbf4d75fcfab0f94b6686d74`, blob
  `e26e9f8f390c9bbf49617c393565c018ecb2f4e2`, SHA-256
  `d64ec6f5036826c485b6332e8ee5a9072ba6f07c910772f6295c2ebb64f33ec4`.

Those bytes confirm the real scoring seeds are `32452843`, `49979687`, and
`67867967`; `86028121` is qualification-only. They also confirm the inherited
write-signal predicate is not merely “correct K chooses the answer”: it
requires, separately on every seed, correct-K success at least 60/120, K0 and
Kw each at most 30/120, and gaps of at least 18/120.

## Repairs in v1.1 that survive review

V1.1 correctly retracts the invented third scoring seed, replaces an
unreachable 0.50 arm with a constructed-control idea, and finally defines a
ray dose `Delta K = rho * ||K0||_F * U`. It also forbids silent clamping and
permits non-monotonic outcomes. These are real repairs. They do not close the
following hard stops.

## FATAL findings

### F1 — the historical entry guard still kills the ladder it is meant to test

V1.1 says a former cap that “would bind” makes a dose `DOSE_UNREACHABLE`.
From v1.1's own corrected rows, the historical entry cap is reached at
approximately `rho = 0.03690`, `0.03570`, and `0.03614` on the three scoring
seeds. Thus `rho = 0.06`, `0.12`, and `0.25` are rejected on every seed before
the detector is tested; a larger constructed positive control is rejected the
same way. The document calls the cap a reporting guard but still gives it
veto authority. That preserves the original instrument defect under a new
name.

V1.2 must distinguish physical admissibility from historical budget policy.
Finite, reciprocal, nonnegative K may constrain the physical ray. The old
Frobenius and entry budgets must be descriptive flags only: they may not
clamp, rotate, or reject a sensitivity dose. If nonnegativity ends the ray,
emit a separate `PHYSICAL_RAY_BLOCKED`-type outcome rather than calling the
detector insensitive.

### F2 — the positive control is scoring-cohort calibration and proves too little

`rho_PC` is selected using the same three fresh seeds later scored, the true
pattern bank, and the same diagnostic energy family. This is not a disjoint
instrument control. Worse, the stated correct-pattern energy margin does not
entail the inherited full predicate: it says nothing about K0 and Kw staying
at or below 30/120 or about both 18/120 background-subtracted gaps. A PC miss
therefore cannot have the exclusive interpretation “the detector is broken.”

V1.2 must either construct the control on a disjoint control cohort and prove
the complete frozen predicate before scoring, or demote it to a
self-consistency diagnostic and withdraw the exclusive inference. It must
freeze one exact margin (not `m >= 0.05`), normalization, candidate/trial
domain, search root and finite grid, arithmetic and rounding, tie law,
all-seed aggregation, admissibility rule, and no-control outcome.

### F3 — `OD` is supplied-answer verification, not a decoder

The proposed oracle-decoder is handed the correct pattern index and asked only
to confirm the energy ordering. It cannot fail by choosing the wrong content,
so it does not separate “the write carries information” from “the reader is
dull.” It is an easier truth-assisted verification of the same oracle fact.

The replacement must choose among candidates without the answer. A suitable
diagnostic may use the cue and the written increment `Delta K = K - K0`,
choose a candidate from that object alone, and expose truth only to the
terminal scorer. It needs K0/no-write, wrong-content, and corruption controls.
Any truth-assisted construction must be named as diagnostic instrumentation,
never as a lawful Living Mind reader.

### F4 — D0 does not reproduce the original write

The original constructor chooses one common dose from the minimum of the
correct and wrong proposals' norm, entry, and nonnegativity capacities, then
steps one float toward zero. Its realized seed ratios were approximately
`0.0311`, `0.0357`, and `0.0339`. V1.1's fixed `rho = 0.03` ray write is a
different operation and amplitude on every seed. It cannot be called a
regression reproduction.

V1.2 must rebuild D0 with the exact frozen constructor and compare exact
committed summaries/digests on the burned seeds, for regression only. If that
cannot be bound, remove the reproduction claim.

### F5 — the execution matrix and terminal law are not frozen

V1.1 does not enumerate the exact dose x seed x carrier x reader matrix; does
not define the no-write predicate; does not state how a failed seed aggregates;
does not define the monotonicity statistic; calls the smallest point on a
finite grid a “floor”; and lists overlapping tokens without strict first-match
precedence. `DOSE_UNREACHABLE`, `NO_CONSTRUCTIBLE_CONTROL`, `NON_MONOTONE`,
`INCONCLUSIVE`, and the two headline tokens can co-occur with no governing
rule.

V1.2 must freeze the complete matrix, exact per-arm predicates, all-seed rule,
monotonic metric, a finite-grid **bracket** rather than an exact floor, and one
total first-match outcome order. No choice may remain for the builder.

### F6 — the new quantitative diagnostic is not evidence-bound

`LMEV-0070` binds the v1.1 prose file, but neither it nor v1.1 binds a committed
raw diagnostic that yields the corrected `||Delta K||`, `||K0||`, ratio, and
maximum-entry rows. The original sealed chain exists and is readable, but the
new regenerated measurement is an unreceipted assertion. The report cannot
promote it merely because its arithmetic is plausible.

V1.2 must bind the exact original chain and a committed, reproducible
diagnostic receipt, or remove all quantitative claims that depend on the
unbound regeneration. Abbreviated commit names and a narrative reference to
chat review are not evidence bindings.

## Required disposition

No build or run is authorized. Preserve v1, v1.1, `LMEV-0069`, `LMEV-0070`,
and this FATAL byte-for-byte. A future author distinct from this referee may
write v1.2 by a new commit only after closing F1-F6. The earlier
`WRITE_SIGNAL_ABSENT` result remains valid at its independently reviewed,
narrow scope; it is neither retracted nor re-scored here. RETENTION remains
unpromoted.
