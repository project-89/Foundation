#!/usr/bin/env bash
set -euo pipefail

# Developer check frozen before authoring; not a canonical research run receipt.
lake -f lakefile.toml -R --rehash --no-cache build \
  Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCoreUpdateCompatibility
lake -f lakefile.toml -R --rehash --no-cache env lean --run \
  experiments/lm_core/formalization/iv03_core_update/axiom_audit.lean
