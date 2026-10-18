"""d183: the slow store's sleep refit as a correlation (Hebbian) outer product instead of a ridge least-squares solve.
_ls_T__V014t fits T by ridge LS (LS_LAMBDA 1.0) on the archive's masked cue pair products -> code phasors, then scales
to t_cap and applies the entry and row caps (T_ROW_CAP 1.10). With the ~4-6 noisy, masked presentations per cue the
archive holds, the LS solve overfits: fitted offline to m cues of the capacity world, the store reads its cues at
1.00 / 0.99 / 0.83 / 0.66 / 0.58 / 0.55 for m = 4 / 8 / 12 / 16 / 20 / 24, which is the load curve the capacity runs show
(DESIGN 8.9). The ridge limit lambda -> infinity is T ∝ X^H Y, the correlation of pair products with codes: 1.00 /
1.00 / 0.99 / 0.94 / 0.93 / 0.83 on the same test (three seeds: 24 cues 0.80-0.87). It needs no matrix solve; it is
the outer-product rule a correlation-based replay accumulates. HebbRefitV4 is V4 (gated_arms.DriveIndexHopTwinU3) with
that refit; the refit's scaling, caps, items and the sleep acceptance test (slow accuracy must not drop) are V4's."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from learner_v015 import IU, JU, project_T  # noqa: E402
from gated_arms import DriveIndexHopTwinU3  # noqa: E402


class HebbRefitV4(DriveIndexHopTwinU3):
    def _ls_T(self, org, items, codes):
        W = np.stack([np.where(m, np.exp(1j * c), 0.0) for c, m, _a in items])
        X = W[:, IU] * W[:, JU]
        Y = np.exp(1j * codes[np.array([a for _c, _m, a in items])])
        T = (X.conj().T @ Y).T
        T = T * (org.t_cap / max(np.abs(T).max(), 1e-12))
        self.hebb_refits = getattr(self, 'hebb_refits', 0) + 1
        return self._cap_T_rows(project_T(T, org.t_cap, org.t_scope))
