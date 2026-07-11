# N2 C9 theory/checker referee — 2026-07-11

**Referee:** `codex-n2-c9-theory-referee`

**Independence:** procedurally fresh context; not an independent scientific
replication

**Reviewed source commit:**
`61d3101f9c95733429aae4ff615e688bd3388fa0`

**Reviewed handoff commit:** `ea15fd9`

**Certificate-instrument verdict:** **FATAL**

**Lean analytic-skeleton verdict:** **PASS-WITH-PUNCHES**

This transcript was persisted by the repair scout from the referee handoff. The
referee made no changes to the reviewed worktree.

## Blocking defect: rounded arithmetic was accepted as proof

`check.py` used `Decimal.sqrt()` under the default decimal context and then
compared a submitted nearest-distance upper bound to the rounded result. A
finite decimal rounded *below* the true value could therefore pass as an upper
bound.

For the valid root box, the exact farthest squared distance to the nearest
codeword is

`1/5000`.

The decimal

`0.014142135623730950488016887242`

is below `sqrt(1/5000)`, but the old rounded-square-root comparison could accept
it. Exactly,

```text
claim^2 =
49999999999999999999999999999314242287890508342735591641 /
250000000000000000000000000000000000000000000000000000000000

required = 1 / 5000

required - claim^2 =
685757712109491657264408359 /
250000000000000000000000000000000000000000000000000000000000
```

The difference is strictly positive. Ordinary default-context `Decimal`
addition and multiplication create the same directedness risk in gradient,
Gershgorin, and isolation inequalities. Every proof-relevant operation must use
exact rationals (or rigorously directed interval arithmetic), and decoder
distances should be compared after squaring rather than taking an unchecked
square root. The rounded-down witness above is a required regression.

## Certificate punches

- `trace_sha256` and `energy_interval_sha256` were syntax-checked arbitrary
  hashes, not links to executable data.
- `previous_sha256` accepted any syntactically valid hash rather than a known
  predecessor.
- convergence status, free-incidence rank, automorphism membership, and parts
  of RNG use were self-attested declarations.
- the saddle, gauge, and false-barrier fixtures changed declarations or method
  labels instead of executing negative-curvature, unanchored-null, or low-path
  countermodels.

Schema v1 must either make each property executable against a frozen synthetic
model/predecessor or remove the property from its claims and reject the
unsupported metadata.

## Lean assessment

The residual convention and exact C9 winding-index count are correct. The Lean
file is a useful generic analytic skeleton, but it constructs no concrete
`Fin 9` phase vector and proves no critical point of a concrete C9 or full-N1
energy. The isolation theorem is pointwise, while its NodeMeta title described
a certified lower escape barrier. Either package the required universal
boundary/path statements or narrow the title and explicitly retain the global
enclosure and path-crossing obligations.

## Confirmed discipline

- The three Python tests and ten mutation fixtures passed at the reviewed
  commit.
- Full-N1 scope was hard rejected.
- No continuation, candidate sweep, feasibility claim, packet promotion, or
  packet transition occurred.
- `LM-N2-C9-THEORY` correctly remained at `scout`.

## Required disposition

Keep the packet at `scout`. Repair exact arithmetic, executable linkage, and
countermodels; re-run the Python battery and Lean/GenViews audit; then obtain a
fresh review of the repaired clean commit before any production evaluator or
continuation work.
