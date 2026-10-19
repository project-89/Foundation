"""d193/d194: the separation report's levers together (DESIGN.md 9.5): P1 the angular identity statistic (angular_arms), P2 the
near-band release guard and near-seen trace, P5 no untested reopen (separation_arms), on d190's index values (P4,
index_value_arms). Every threshold is derived: the identity tables from the W1 world model and rho0 (P1), the release
and near-seen bands from the L1 law (P95_OTHER and (1 + rho0)/2 S(n)), the index read from V4's margin.
d193a: P1 alone on d187b (angular_arms.AngularIdentityU3) is the ablation."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from angular_arms import AngularIdentityU3  # noqa: E402
from separation_arms import NoUntestedReopenMixin, NearGuardMixin  # noqa: E402
from index_value_arms import IndexValuesMixin, _drive_index_values  # noqa: E402


class SeparationLeversU3(NoUntestedReopenMixin, NearGuardMixin, IndexValuesMixin, AngularIdentityU3):
    """d193: P1 + P2 + P4 + P5."""
    respond = _drive_index_values


class SplitRoomMixin:
    """P6 (room for splits): a split decided while every register is carved never takes effect, because
    `address__V014a` allocates a split target only from free registers (DESIGN.md 9.4: world 102's split had no
    register). After each episode, if some split has no target yet and no register is free, make room the way the
    eviction gate does for a newcomer: recycle the stalest uncommitted register idle for the stale window, else release
    a committed memory the store answers (CONSOL_OK, with P2's guard and contested set). Nothing is tuned: the stale
    window and the release test are the gate's own."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if not self.frozen and self.committed is not None:
            self._make_split_room(org)
        return (a, r)

    def _make_split_room(self, org):
        sp = getattr(self, 'splits', {}) or {}
        sr = getattr(self, 'split_reg', {}) or {}
        pending = any(bool(self.carved[int(w)]) and (int(w), j) not in sr for w, lst in sp.items() for j in range(len(lst)))
        if not pending or (~np.asarray(self.carved, bool)).any():
            return
        regs = self._regs(org)
        unc = np.flatnonzero(~np.asarray(self.committed, bool) & np.asarray(self.carved, bool))
        stale = unc[self.clock - self.last_use[unc] >= self._stale_k()] if unc.size else unc
        if stale.size:
            v = int(stale[np.argmin(self.last_use[stale])])
            self._free_register(org, v)
            self.split_room_recycles = getattr(self, 'split_room_recycles', 0) + 1
            return
        v = self._try_release(org, regs)
        if v is not None:
            self.split_room_releases = getattr(self, 'split_room_releases', 0) + 1


class SplitRoomLeversU3(SplitRoomMixin, SeparationLeversU3):
    """d194: d193 + room for pending splits (P6-room)."""


from store_evidence_arms import EvidenceRidgeMixin  # noqa: E402


class EvidenceLeversU3(EvidenceRidgeMixin, SplitRoomLeversU3):
    """d196: d194 + the slow store's ridge by evidence maximization (store_evidence_arms; offline on 8 captured
    capacity states: store-only 0.783 -> 0.834 on all cues, 0.826 -> 0.887 on store-held cues, 8/8)."""


from control_arms import NoiseReplicaMixin  # noqa: E402


class EvidenceLeversNoise1U3(NoiseReplicaMixin, EvidenceLeversU3):
    """d196 noise replicate k = 1 (control_arms.NoiseReplicaMixin)."""
    NOISE_K = 1


class EvidenceLeversNoise2U3(NoiseReplicaMixin, EvidenceLeversU3):
    """d196 noise replicate k = 2."""
    NOISE_K = 2



class EvidenceLeversExclusiveU3(EvidenceLeversU3):
    """d197: a read twin of d196 (identical training) with an EXCLUSIVE excess winner-take-all (excess_wta 0): only the
    register with the best size-aware excess settles. d196's near-copy losses are partial (read mixing: an A presentation
    reaches a young near-copy register within the 0.05 band about half the time, since its excess is only
    -(1 - rho_c) S(n_S)), and SpineRead.protected_nearCopies_resolved with presentation noise leaves no positive band
    that resolves young near-copy registers: the derived band is 0."""
    DI_KW = dict(EvidenceLeversU3.DI_KW, excess_wta=0.0)
