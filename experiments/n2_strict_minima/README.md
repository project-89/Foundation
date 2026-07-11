# N2 strict-minimum instrument fixtures

This directory currently contains no C9 continuation output. `fixtures/` is a
deterministic mutation battery for the version-1 witness checker. The sole
passing artifact is an explicitly synthetic two-dimensional quadratic root. The
checker evaluates that fixed quadratic's gradient, Hessian, symmetry convention,
and decoder codebook rather than trusting arbitrary fixture hashes.
Every `reject_*.json` file is a small, reviewable mutation applied to that base
artifact by `certs/n2_strict_minima/test_checker.py`.

These files exercise the certificate boundary before any expensive physics is
run. They must not be counted as minima, labels, basins, or evidence of vehicle
feasibility.
