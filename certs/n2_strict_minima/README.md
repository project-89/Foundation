# N2 strict-minimum exact self-test — schema v1

Version 1 is deliberately small enough to be executable end to end. Its sole
positive model is the anchored rational quadratic

`H(x,y) = x² + (1/10)xy + (9/10)y²`.

The checker binds the model, energy, and analytic root by fixed hashes. It uses
`fractions.Fraction` for every proof-bearing operation: gradient interval
enclosures, Gershgorin curvature, decoder margins, and `m r² / 2`. Decoder
distance bounds are compared after exact squaring; the checker never calls a
square root. The frozen anchor and unequal Hessian diagonal make the gauge and
two-coordinate permutation cases executable facts rather than certificate
declarations. `DIRECTION_AUDIT.md` records every acceptance inequality and its
safe direction.

Input numerals are bounded decimal strings, not a claim of unique decimal
spelling: equivalent spellings may denote the same exact rational, but strings
longer than 256 characters and conversion failures reject deterministically.
Startup checks bind the executed Hessian, root, decoder, dimensions, energy
identity and analytic gradient to the separately hashed frozen specifications.

The checkpoint is genesis-only. `previous_sha256` must equal the fixed genesis
identifier and `payload_sha256` is recomputed over the complete instance/root
payload.

Version 1 does **not** certify:

- a convergence trace or numerical discovery process;
- use of an RNG;
- a general graph rank or automorphism enumeration;
- the N1 trigonometric energy;
- a concrete `Fin 9` C9 phase vector;
- continuation of any analytic branch into the full torus.

Those fields are rejected rather than accepted as self-attestation. In
particular, `full-n1-continuation` fails closed. A PASS is an instrument
self-test, never evidence that C9 has four full-torus minima.

Three frozen exact countermodels exercise the scientific failure modes rather
than changing verdict labels:

- a saddle with an explicit negative-curvature direction;
- an unanchored Laplacian with an explicit gauge null vector;
- a positive quadratic where a sampled chord has energy 10 but an explicit
  curved polyline exits the same radius with continuous-path upper bound 1.

For the curved path, positive-definite quadratic convexity makes the maximum
vertex energy an upper bound on every linear segment.

Run everything with bytecode disabled:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 certs/n2_strict_minima/test_checker.py
PYTHONDONTWRITEBYTECODE=1 python3 certs/n2_strict_minima/check.py \
  experiments/n2_strict_minima/fixtures/valid_synthetic.json --json
PYTHONDONTWRITEBYTECODE=1 python3 certs/n2_strict_minima/check.py \
  experiments/n2_strict_minima/fixtures/countermodel_curved_low_path.json --json
```

This scout instrument is not wired into global CI. Independent review must
precede any CI promotion or production schema.
