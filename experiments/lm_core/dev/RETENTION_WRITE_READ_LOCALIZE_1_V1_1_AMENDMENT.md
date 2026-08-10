# RETENTION-WRITE-READ-LOCALIZE-1 v1.1 amendment

Status: frozen amendment, committed before implementation or qualification.

This document amends only the lawful-reader arms and their pass condition in
`RETENTION_WRITE_READ_LOCALIZE_1_PREREG.md`.  Every other clause of that
preregistration remains in force and the original file remains byte-unchanged.

## 1. Defect being closed

The v1 protocol evaluated both lawful readers only on written carrier K.  A
reader could therefore have met its absolute success threshold while behaving
identically on baseline K0 or wrong-content Kw.  Such an outcome would not show
that the reader extracted the written signal and could not localize the failure
between write and read.

No scoring seed was executed before this defect was found.

## 2. Amended actual arms

Every one of the same 120 trials is now evaluated under exactly these ten arms:

1. correct K, energy oracle;
2. K0, energy oracle;
3. wrong-content Kw, energy oracle;
4. cue-only tied oracle;
5. correct K, lawful direct reader;
6. K0, lawful direct reader;
7. wrong-content Kw, lawful direct reader;
8. correct K, lawful functional reader;
9. K0, lawful functional reader; and
10. wrong-content Kw, lawful functional reader.

All reader arms receive only their named coupling plus the declared cue.  The
pattern bank remains confined to the terminal evaluator and diagnostic oracle.

## 3. Amended lawful-reader condition

The direct reader passes a scoring seed only when all four clauses hold:

- correct-K direct successes are at least 60/120;
- K0 direct successes are at most 30/120;
- Kw direct successes are at most 30/120; and
- correct-K direct successes exceed each control count by at least 18/120.

The functional reader passes a scoring seed only when all six clauses hold:

- correct-K functional successes are at least 60/120;
- K0 functional successes are at most 30/120;
- Kw functional successes are at most 30/120;
- correct-K functional successes exceed each control count by at least 18/120;
- correct-K, K0, and Kw functional nonconvergence counts are each below 7/120;
  and
- every success count excludes a nonconverged trial, as in the inherited
  terminal evaluator.

A named reader passes the experiment only if that same reader passes separately
on all three scoring seeds.  Readers cannot be mixed across seeds and pooled
totals cannot rescue a failed seed.

## 4. Outcome interpretation

The v1 first-match token order is unchanged.  Under the amended condition:

- `SIGNAL_PRESENT_READER_FAIL` means the energy oracle detects a
  content-specific written signal on every seed, but neither frozen lawful
  reader extracts that signal with matched baseline and wrong-content controls;
  and
- `WRITE_READ_PASS` means both the write-signal bar and at least one single
  content-specific lawful reader pass every seed.

This amendment grants no broader memory, delay, maintenance, sequence,
integration, claim, packet, capability, rung, or independent-validation credit.
