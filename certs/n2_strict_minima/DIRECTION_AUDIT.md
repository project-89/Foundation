# Schema-v1 directedness audit

All quantities below are `fractions.Fraction`. “Claim” means a value supplied
by the artifact; “exact” means recomputed from a frozen in-code object.

| Quantity | Safe acceptance inequality | Why |
|---|---|---|
| Gradient interval lower | `claim_lo <= exact_lo` | A lower enclosure endpoint may move outward/down, never inward/up. |
| Gradient interval upper | `claim_hi >= exact_hi` | An upper enclosure endpoint may move outward/up, never inward/down. |
| Uniqueness/curvature lower | `0 < claim <= exact_gershgorin_lower` | A certified lower bound may be weakened, never raised above the proven bound. |
| Nearest-code distance upper | `claim >= 0` and `claim^2 >= exact_max_distance^2` | Squared comparison avoids a rounded square root; an upper bound may only move up. |
| Second-code distance lower | `claim >= 0` and `claim^2 <= exact_min_distance^2` | A lower bound may only move down. |
| Decoder margin | `margin = second_lower - nearest_upper` and `margin >= pinned_minimum > 0` | Subtracts a safe upper bound from a safe lower bound. |
| Ball curvature lower | `0 < claim <= root_lower` and `claim <= exact_global_lower` | The ball bound cannot exceed either established lower bound. |
| Isolation barrier lower | `0 < claim <= m*r^2/2` | The lower barrier may be weakened, never inflated. |
| Curved-path countermodel | `path_upper < false_claimed_lower <= chord_energy` | An explicit continuous path below the purported lower bound refutes it. |
| Checkpoint predecessor | `previous == frozen_genesis_sha256` | A syntactically valid arbitrary hash is not a link. |
| Checkpoint payload | `payload_sha256 == SHA256(canonical payload)` | Binds every instance and root field exactly. |

For the regression box `[-0.01,0.01]^2`, the nearest-code maximum squared
distance is exactly `1/5000`. The finite decimal
`0.014142135623730950488016887242` has square strictly below `1/5000`; it is
therefore rejected as a purported upper bound.

No default-context decimal arithmetic, binary floating point, or square root is
used in a proof-bearing comparison.
