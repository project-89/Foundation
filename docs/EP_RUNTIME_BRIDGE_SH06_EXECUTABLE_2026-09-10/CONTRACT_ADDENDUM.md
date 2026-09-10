# Corrected exact storage and executable-body contract

The initial CONTRACT.md and FATAL review remain immutable. This addendum is
frozen before source authoring and addresses the independent contract attack.

External wire type is an ordered pair of integers, coordinate 0 followed by
coordinate 1. Encoding is exactly `(k 0 + 32768, k 1 + 32768)`; decoding accepts
iff BOTH values are in 0..65536 inclusive and subtracts 32768 from each accepted
coordinate. No modulo, clipping, reordering or alternate bijection is allowed.
Prove that encoding any Initial state equals SH05 `pack` coordinatewise after
the canonical integer cast; decoding an external pair representing any SH05
`Stored` equals `unpack`; successful decoding is equivalent to the stated
range checks; and encode/decode is an exact Initial round trip. Accepted
decoded states satisfy Initial. These are two logical integers, not a claim of
five serialized bytes or a fixed-width executable allocation.

The runtime operations and refinements must be ordinary safe executable Lean
definitions; no `implemented_by`, `extern`, unsafe bodies, axiom declarations,
opaque body replacement, `native_decide`-based proof shortcuts or `sorry`.
An audit utility may use Lean's unsafe environment-loading API solely to inspect
compiled artifacts; it is outside the executable learner's trusted definition.
Source review must examine computational paths in addition to the axiom census.

Fixed diagnostic vectors include nonconstant innovation sequences with both
hold/resample polarities and nonconstant trial batches with distinct branches.
They also execute the full 16384-trial admitted operation rather than only a
branch-total shortcut. Their expected values are analytically specified before
execution; no sampling or outcome-driven tuning occurs. All original finite
authoring budgets and broader SH06 exclusions remain unchanged.
