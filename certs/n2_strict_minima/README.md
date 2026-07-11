# N2 strict-minimum witness checker — schema v1

This is the fail-closed algebra/integrity layer for a future C9 continuation
certificate. It checks exact decimal interval witnesses for convergence,
interval-Newton root containment, a positive Gershgorin eigenvalue lower bound,
gauge removal and symmetry representatives, decoder interval margins, and the
safe-direction isolation bound `m*r^2/2`. It also checks content hashes,
checkpoint sequencing, and SHA-derived RNG seeds.

Version 1 accepts **only** `synthetic-checker-self-test`. Its executable model is
the anchored quadratic
`H(x,y) = x² + 0.1xy + 0.9y²`: the checker binds its configuration and analytic
specification by hash, evaluates gradient intervals from each submitted box,
checks Hessian bounds against the exact matrix, and recomputes codebook-distance
bounds. Thus the passing fixture tests real arithmetic, not only JSON shape.

Version 1 intentionally rejects `full-n1-continuation`: no reviewed interval
evaluator for the actual N1 trigonometric energy exists yet. Consequently, its
PASS is still an instrument self-test, never evidence that C9 has four full-torus
minima. A later schema version must compute the energy/gradient/Hessian
enclosures from a frozen N1 configuration rather than trusting their declaration.

Run the valid witness and all deterministic mutations:

```bash
python3 certs/n2_strict_minima/test_checker.py
python3 certs/n2_strict_minima/check.py \
  experiments/n2_strict_minima/fixtures/valid_synthetic.json --json
```

The mutation set rejects malformed roots, unconverged endpoints, saddles,
unremoved gauges, duplicate semantic labels, sampled-path false barriers,
salted RNGs, and malformed checkpoints. The checker uses only the Python
standard library. It is not wired into global CI while `LM-N2-C9-THEORY` remains
a scout packet; a reviewed production schema and packet transition should make
that wiring explicit.
