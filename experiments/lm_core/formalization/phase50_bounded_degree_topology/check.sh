#!/usr/bin/env bash
set -euo pipefail

# Developer verification only: one build and one all-owned-declaration audit.
lake -f lakefile.toml -R --rehash --no-cache build \
  Foundation.Rung0_Substrate.BoundedDegreeLearningGadgets \
  Foundation.Rung0_Substrate.BoundedDegreeLearningGadgetCascade \
  Foundation.Rung0_Substrate.BoundedDegreeLearningGadgetProcess \
  Foundation.Rung0_Substrate.TwoSquareLocalLearning
lake -f lakefile.toml -R --rehash --no-cache env lean --run \
  experiments/lm_core/formalization/phase50_bounded_degree_topology/axiom_audit.lean
