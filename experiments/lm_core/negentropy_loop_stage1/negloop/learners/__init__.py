"""Arm registry. Baseline agents add their classes here (name -> class)."""

from .contrast import A1OneBody, A1Replica, BPrecise, ContrastLearner

ARMS = {cls.name: cls for cls in (A1OneBody, A1Replica, BPrecise)}

__all__ = ["ARMS", "ContrastLearner", "A1OneBody", "A1Replica", "BPrecise"]

# Digital and readout baselines (D, E, F): backprop.py, reservoir.py, kv.py
from .backprop import DBackprop  # noqa: E402
from .kv import FKV  # noqa: E402
from .reservoir import EReservoirPos, EReservoirSigned, ReservoirLearner  # noqa: E402

ARMS.update({cls.name: cls for cls in (DBackprop, EReservoirPos, EReservoirSigned, FKV)})
__all__ += ["DBackprop", "EReservoirPos", "EReservoirSigned", "ReservoirLearner", "FKV"]

# Oscillator-family and floor nulls (C, G, H, I): gaussian_twin.py, osc_nulls.py
from .gaussian_twin import CGaussianTwin  # noqa: E402
from .osc_nulls import GHeatMatched, HNativeCLR, IFrozen, IShuffled  # noqa: E402

ARMS.update({cls.name: cls for cls in (CGaussianTwin, GHeatMatched, HNativeCLR, IFrozen,
                                        IShuffled)})
__all__ += ["CGaussianTwin", "GHeatMatched", "HNativeCLR", "IFrozen", "IShuffled"]
