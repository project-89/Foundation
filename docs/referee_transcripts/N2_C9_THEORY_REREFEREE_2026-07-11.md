# N2 C9 exact-checker re-referee — 2026-07-11

**Referee:** `codex-n2-c9-theory-referee`

**Independence:** fresh adversarial re-review context; not an independent
scientific replication

**Reviewed repair commit:**
`4bce891abddc8df149bf445c14a5bd08d7e1ebef`

**Verdict:** **PASS-WITH-PUNCHES** for the quarantined schema-v1 instrument and
Lean analytic skeleton

**Scientific disposition:** no C9 feasibility inference; remain at `scout`

The re-referee was read-only and made no changes to the reviewed worktree.

## Prior FATAL: repaired

The proof-bearing checker paths now use exact `fractions.Fraction` arithmetic.
Decoder distances are compared by exact squares; no rounded square root enters
an acceptance inequality. Gradient enclosures, Gershgorin bounds, decoder
margins, isolation algebra, and countermodel energies all use exact rationals
with the safe inequality directions recorded in `DIRECTION_AUDIT.md`.

The referee replayed the original exploit using

`nearest_distance_upper = 0.014142135623730950488016887242`,

which is rounded below `sqrt(1/5000)`. The payload hash was recomputed so a stale
checkpoint could not mask the test. The repaired checker rejected it because
the claimed upper bound squared is strictly below the exact required squared
distance. The dedicated regression also passes.

## Executed validation

- Python suite: **5/5 PASS**.
- Twelve directedness/schema mutations reject, including the rounded-down
  decoder witness, inward gradient rounding, outward second-distance rounding,
  curvature inflation, isolation inflation, arbitrary predecessor hash,
  unsupported convergence/RNG metadata, duplicate labels, malformed payload,
  and forged model identity.
- Frozen saddle countermodel: exact curvature `-1`.
- Frozen unanchored-gauge countermodel: exact null curvature `0`.
- Frozen high-chord countermodel: sampled chord energy `10`; explicit curved
  continuous-path upper bound `1`.
- Genesis checkpoint linkage is exact and payload content is recomputed.
- Self-attested convergence, RNG use, and rank/automorphism fields are refused.
- Full-N1 scope remains hard rejected.

## Lean disposition

The winding convention and exact four-branch count remain accepted. The repair
explicitly states that it constructs no concrete `Fin 9` critical point and no
full-N1 root. The isolation registry node now uses the universal-boundary lemma
and explicitly carries no path-crossing theorem. This is an analytic skeleton,
not vehicle feasibility.

The re-referee did not independently run the integrated Lean build. The exact
repair must therefore compile and regenerate the registry again after
integration. The scout supplied an isolated build/GenViews receipt, but the
integrated tree remains the release gate.

## Residual punches

1. **Countermodel success semantics.** Countermodels intentionally exit zero
   when a negative witness is successfully verified. Any CI wiring must label
   these as `COUNTERMODEL` regressions and must never count their exit status as
   positive physical evidence.
2. **Cross-assert frozen objects.** Before schema v1 becomes a durable
   instrument, startup checks should prove that evaluator matrices/codebooks,
   hashed config/analytic specifications, and displayed energy formulas agree.
   They are currently adjacent constants but can drift under a later edit.
3. **Decimal spelling and resource bounds.** Rational values are exact, but the
   accepted plain-decimal grammar still permits multiple spellings such as
   trailing zeros and negative zero. Pin canonical spelling if byte identity is
   semantically important, cap digit length, and keep oversize/error paths
   fail-closed against resource abuse.
4. **Integrated verification.** Re-run `lake build`, GenViews, program checks,
   and any newly authorized scout-regression CI on the exact integrated commit.

## Authorization boundary

Wiring this checker into CI as an explicitly labeled **scout regression** is
acceptable after integration. Such wiring is not evidence, a production
certificate, or permission to continue C9 into the full torus. No packet
promotion, transition, sweep, fallback activation, or feasibility claim is
authorized by this verdict.
