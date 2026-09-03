#!/usr/bin/env bash
set -euo pipefail

# One combined developer check; not a canonical research run receipt.
lake -f lakefile.toml -R --rehash --no-cache build \
  Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetSharpGood \
  Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCountCoreGeneratorCompatibility
lake -f lakefile.toml -R --rehash --no-cache env lean --run \
  experiments/lm_core/formalization/iv04_iv05_bundle/axiom_audit.lean
