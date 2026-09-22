# B15 sole prospective clarification

2026-09-22, following independent initial HOLD on frozen621f5ba5. No new
implementation, compilation or fixture/learned-corpus execution occurred.
Byte-identical engine modules were copied and hash checked only.

1. A bank has **48 signed integer coordinates**, converted into **96 dual-rail
   nonnegative coefficients plus three anchor coefficients**, stored as
   **198 directed incidences**. These are distinct accounting objects; original
   integer weights, graph indices and all kernel arrays coexist and are paid.
2. Add exactly four invalid raw-protocol cases after the original eight:
   duplicate `steps` field; floating-point weight `0.0`; trailing nonwhitespace
   after valid JSON; and an overlong line of 16,385 ASCII spaces before newline.
   Immediately after the oversized line, send one valid case1 evolved512
   request in the SAME process. Require correct recovery, expected phase/error
   gate and no parser state carryover. Thus qualification has **65 valid reader
   requests and 12 invalid requests, 77 total**, plus the unchanged four
   evaluator-only error-ruler checks. All16 original numerical banks and64
   original valid requests remain unchanged; the added65th is protocol recovery,
   not an extra selected numerical trial. The bounded reader must drain an
   oversized line without allocating beyond its stated16KiB input buffer.

All thresholds, dt,512steps, controls, no-retry rule, budgets and future
full-query denominators remain fixed. Accuracy applies only to qualified
fixtures/traces, not every representable bank or transcendental implementation.
Phase-mediated readout of digital writes is not oscillator-native learning.
