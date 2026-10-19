"""d203: routing follows reading. d199 (per-presentation read diagnosis of d196, world 106) found d196's near-copy A
losses come from SHADOW registers: an uncommitted register keyed on A, with no action, that is the drive-argmax for
A's presentations while A's committed register answers them. During S training the near-copy captures it (fails with
A's answer, explores, commits S's answer) and it keeps its A-built key, so A presentations reach it as often as A's own
register and get S's answer about half the time (DESIGN.md 9.15).

Why a shadow grows: the base address (`fn__learners_2s__address`) routes a presentation to the RAW key-match argmax
among carved registers, committed or not. A committed register's key is frozen at commit (keys are written only while
a register is uncommitted), but a spare keeps adding every presentation routed to it (`crm_key`, failures included).
By the L1 law the expected self-match of an n-sample key is S(n), increasing in n, so the spare's raw match overtakes
the memory's, it wins more routes, its key grows further: a positive feedback that starves the memory and leaves an
A-keyed spare for the near-copy to capture.

The read (V4) already removes this size bias: it compares registers by the excess m - S(n) and lets every register
within the excess band (`excess_wta`) of the best settle together, committed registers answering. Rule: route the
same way. Among carved registers above the novelty boundary theta_new, take the best EXCESS; if that register is
uncommitted and a committed register lies within the read's excess band of it, route to the committed register (the
memory that answers this presentation at test). A spare then gets a presentation only when no memory explains it as
well, so it cannot shadow a memory. Nothing is tuned: S(n) is the L1 law, theta_new the existing novelty boundary, the
band the read's own excess_wta (SpineRead.organism_tolerance)."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import learner_v015 as LV  # noqa: E402
from combined_arms import EvidenceLeversU3  # noqa: E402


class ExcessAddressMixin:
    def fn__learners_2s__address(self, org, cue, mask, regs):
        carved = np.flatnonzero(self.carved)
        if carved.size and self.committed is not None:
            m = np.array([self.key_match(org, cue, mask, regs[w]) for w in carved])
            ok = m >= self.theta_new
            if ok.any():
                bias = np.array([LV.S_law(max(int(self.n_acc[w]), 1)) for w in carved])
                ex = np.where(ok, m - bias, -np.inf)
                j = int(np.argmax(ex))
                com = np.asarray(self.committed, bool)[carved] & ok
                band = float((getattr(self, 'DI_KW', {}) or {}).get('excess_wta') or 0.05)
                if not com[j] and com.any():
                    exc = np.where(com, ex, -np.inf)
                    jc = int(np.argmax(exc))
                    if exc[jc] >= ex[j] - band:
                        j = jc
                        self.committed_first_routes = getattr(self, 'committed_first_routes', 0) + 1
                if j != int(np.argmax(np.where(ok, m, -np.inf))):
                    self.excess_reroutes = getattr(self, 'excess_reroutes', 0) + 1
                return (int(carved[j]), True)
        return super().fn__learners_2s__address(org, cue, mask, regs)


class ExcessAddressEvidenceLeversU3(ExcessAddressMixin, EvidenceLeversU3):
    """d203: d196 (angular identity, guards, index values, split room, evidence ridge) + routing that follows the read
    (size-aware excess, committed-first within the read's band)."""


from control_arms import NoiseReplicaMixin  # noqa: E402


class ExcessAddressNoise1U3(NoiseReplicaMixin, ExcessAddressEvidenceLeversU3):
    """d203 noise replicate k = 1."""
    NOISE_K = 1


class ExcessAddressNoise2U3(NoiseReplicaMixin, ExcessAddressEvidenceLeversU3):
    """d203 noise replicate k = 2."""
    NOISE_K = 2


class EvidenceLeversNoiseRep1U3(NoiseReplicaMixin, EvidenceLeversU3):
    """d196 noise replicate k = 1 (paired with d203's)."""
    NOISE_K = 1


class EvidenceLeversNoiseRep2U3(NoiseReplicaMixin, EvidenceLeversU3):
    """d196 noise replicate k = 2."""
    NOISE_K = 2


from combined_arms import DupFreeMixin  # noqa: E402


class DupFreeExcessAddressU3(DupFreeMixin, ExcessAddressMixin, EvidenceLeversU3):
    """d205: d202 (free uncommitted same-stimulus spares at commit) + d203 (routing follows reading): the spare is
    removed when the memory commits, and a spare formed later cannot grow on the memory's presentations."""
