"""d183: the slow store's sleep refit as a correlation (Hebbian) outer product instead of a ridge least-squares solve.
_ls_T__V014t fits T by ridge LS (LS_LAMBDA 1.0) on the sleep items' masked cue pair products -> code phasors, then
scales to t_cap and applies the entry and row caps (T_ROW_CAP 1.10). Offline, with few examples per cue the LS solve
overfits (6 presentations per cue: 24 cues read at 0.50-0.57; double-descent peak at N ~ 120 = the pair-feature count),
while the ridge limit lambda -> infinity, T ∝ X^H Y (the correlation of pair products with codes), reads 0.80-0.87
(DESIGN 8.9). It needs no matrix solve; it is the outer-product rule a correlation-based replay accumulates. The live
learner refits from 285-351 items (about 13 per cue), where the two rules read alike on U3's capacity end states (24
cues 0.783 vs 0.752), so the expected gain is in runs where many cues share the archive. HebbRefitV4 is V4
(gated_arms.DriveIndexHopTwinU3) with that refit; the refit's scaling, caps, items and the sleep acceptance test (slow
accuracy must not drop) are V4's."""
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
