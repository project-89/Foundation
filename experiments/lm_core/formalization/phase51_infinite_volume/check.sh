#!/usr/bin/env bash
set -euo pipefail

# Source-authoring verification only. The two Lake invocations both consume
# the frozen developer invocation budget; this is not canonical qualification.
lake -f lakefile.toml -R --rehash --no-cache build \
  Foundation.Rung0_Substrate.SquareChainLocalLearning \
  Foundation.Rung0_Substrate.CountableMarkedLocalClocks \
  Foundation.Rung0_Substrate.FiniteRangeLineGraphicalProcess \
  Foundation.Rung0_Substrate.SquareChainInfiniteVolume
lake -f lakefile.toml -R --rehash --no-cache env lean --run \
  experiments/lm_core/formalization/phase51_infinite_volume/axiom_audit.lean
