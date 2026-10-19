"""d199: where do d196's near-copy A losses come from? DiagEvidenceLeversU3 = d196 (combined_arms.EvidenceLeversU3) with
a respond wrapper that records, PER PRESENTATION of every evaluation call (gate_w1.evaluate passes all cues at once with
cue_idx None): the nearest cue code (identity), the answer, the read's branch recomputed with the read's own rules
(store claim / register (familiar) / novel), the drive-argmax register with its physical and bit commit state and memory
action. Training and answers are d196's exactly (the wrapper only observes). Output: JSON at $D199_OUT (rewritten each
call)."""
import json
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gated_read as GR2  # noqa: E402
import learner_v015 as LV  # noqa: E402
from combined_arms import EvidenceLeversU3  # noqa: E402
from commit_arms import phys_committed  # noqa: E402
from index_value_arms import store_claims  # noqa: E402


class DiagEvidenceLeversU3(EvidenceLeversU3):
    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        out = EvidenceLeversU3.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        path = os.environ.get("D199_OUT")
        try:
            C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
            if C.shape[0] < 12:
                return out
            bit = self.committed
            phys = phys_committed(org, self, world.action_codes, self.COMMIT_ACT)
            drv = GR2.register_drive(org, self, C, M)
            try:
                self.committed = phys
                claim, kc = store_claims(org, self, C, M, self.DI_KW)
            finally:
                self.committed = bit
            com = np.asarray(self.carved, bool) & phys
            q = (drv >= self.DI_KW["theta"]) & com[None, :]
            known = q.any(1)
            codes = np.asarray(world.cue_codes)
            U = np.where(M, np.exp(1j * C), 0.0)
            ident = np.abs(U @ np.exp(-1j * codes).T).argmax(1)
            rows = []
            ma = getattr(self, 'mem_action', {}) or {}
            for i in range(C.shape[0]):
                b = int(np.argmax(drv[i]))
                rows.append({"cue": int(ident[i]), "ans": int(np.atleast_1d(out)[i]), "truth": int(world.rule[int(ident[i])]),
                             "branch": "store" if claim[i] else ("register" if known[i] else "novel"),
                             "best_reg": b, "best_drive": round(float(drv[i, b]), 3), "best_phys": bool(phys[b]),
                             "best_bit": bool(bit[b]) if bit is not None else None, "best_mem": ma.get(b),
                             "n_qual": int(q[i].sum())})
            rec = getattr(self, '_diag', [])
            rec.append({"clock": int(self.clock), "rows": rows})
            self._diag = rec
            if path:
                with open(path + ".tmp", "w") as fh:
                    json.dump(rec, fh)
                os.replace(path + ".tmp", path)
        except Exception as e:  # observing must never change the run
            self._diag_err = repr(e)
            if path:
                with open(path + ".err", "w") as fh:
                    fh.write(repr(e))
        return out
