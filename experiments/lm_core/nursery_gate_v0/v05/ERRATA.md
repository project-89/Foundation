# Errata for the v0.5 checkpoint documents (append-only; the registered files stay frozen)

- **Dev seeds (P3 in Review c48eff29).** `DESIGN_CHECKPOINT.md`, the `gate.py` docstring and the manifest question say
  the design was fixed on "dev seeds 101-103". The dev diagnostics in `artifacts/dev_diagnostics/` used seeds **101
  and 102 only**. Registered seeds 1-5 were untouched either way.
