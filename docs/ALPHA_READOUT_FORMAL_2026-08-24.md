# Conditional Alpha Readout Formalization (2026-08-24)

**Carrier:** `Foundation/Rung2_Matter_3D/AlphaReadout.lean`  
**Claim:** `PHY-ALPHA-READOUT`  
**Packet:** `PHY-ALPHA-READOUT-FORMAL`  
**Status:** analytic fixed-point skeleton kernel-proven; tight numerical enclosure and physical
identification remain frontier.

## Object identity

The formal object is the fixed point of the explicitly defined map

```text
F(a) = R0(K_BKT)^4 * (pi/4)^(1/sqrt(exp 1) + a/(2*pi)).
```

It is not definitionally the CODATA fine-structure constant. The Lean name
`alphaReadoutMap` means "the current model's readout map," not "nature's alpha."

## Kernel result

`Foundation.Rung2.alphaReadout_existsUnique_unitInterval` proves

```text
exists! a in [0,1], alphaReadoutMap a = a.
```

The proof has two pieces:

1. `coordinatedAlphaMap_strictAnti` proves strict decrease whenever `r > 0`,
   `0 < base < 1`, and `slope > 0`. Therefore two fixed points cannot coexist anywhere on
   the real line. This is stronger and cleaner than relying on a floating-point contraction
   estimate.
2. `coordinatedAlphaMap_exists_fixedPoint_of_bracket` applies the intermediate value theorem.
   For the concrete map, positivity brackets the left endpoint at `0`; the existing kernel
   bound `R0(2/pi) < 0.3033 < 1` and `base^exponent <= 1` bracket the right endpoint at `1`.

The generic theorem `coordinatedAlphaMap_existsUnique_of_bracket` is reusable for a future
tight interval once its two endpoints are kernel-certified.

## Assumption ledger

| Input | Lean representation | Status |
|---|---|---|
| Critical coupling `K_BKT = 2/pi` | `Foundation.Rung1.K_BKT` | **IMPORTED**, not produced by CLR |
| Resultant `R0(K_BKT)` | `alphaReadoutInput` | Coarsely kernel-bounded through `R0_two_div_pi_bound` |
| Coordination `z = 4` | `alphaSelectedCoordination` | **SELECTED** model input |
| Shell base `pi/4` | `alphaShellBase` | Model input; only its `(0,1)` arithmetic is proven |
| Offset `1/sqrt(e)` | `alphaExponentOffset` | Model input |
| Self-consistency slope `1/(2*pi)` | `alphaExponentSlope` | Model input, not a derived QED loop calculation |

## What this does not prove

- It does not derive `2/pi` from the coherence lattice.
- It does not show that diamond coordination emerges dynamically.
- It does not derive the `pi/4`, `1/sqrt(e)`, or `a/(2*pi)` factors from first principles.
- It does not yet kernel-certify `1/a` near `137.032`.
- It does not identify the unique mathematical fixed point with the measured fine-structure
  constant.
- It does not close the linked-cluster or vacuum-polarization correction to CODATA alpha.

The SciPy certificate in `certs/alpha_readout/alpha_cert.py` remains a reproducible numerical
observation, not a proof premise.

## Next proof obligation

Choose rational endpoints around the certificate's fixed point, prove both endpoint brackets by
directed kernel bounds for `Real.exp`, `Real.sqrt`, and `Real.rpow`, and derive a rational interval
for the reciprocal. Only after that enclosure passes the axiom gate should the claim ledger record
the numerical `137.032` result as kernel-certified. Physical identification still requires a
separate scientific argument and referee.

## Validation

```text
lake build Foundation.Rung2_Matter_3D.AlphaReadout
lake env lean --run Tools/GenViews.lean
./foundationctl check --strict
```

