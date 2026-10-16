"""Notebook-only twins of NurseryV015U3 (dev diagnostic d129, 2026-10-16).

Question: on the current suites, is the learning in the substrate or in the controller's digital records? The twins
train EXACTLY as NurseryV015U3: respond is called inside an episode only when the learner is frozen (no suite here
freezes it), and the twin runs the physics read first, so every random stream is consumed as U3 consumes it. Every
answer the twin RETURNS is computed from the controller's digital records alone, with no settle:
  NotebookTwinU3    the nearest labelled memory by the size-aware rule (match - S(n), as READ_EXCESS), over committed
                    registers (own and linked observations, the register's action), consolidated memories (centroid,
                    action, n = examples) and the sleep prototypes (P_sum, P_act, n = members).
  NotebookNNTwinU3  the nearest single labelled observation over the same records plus the episode archive.
With an empty notebook the physics answer is returned (counted: nb_fallback). nb_calls / nb_agree count answers and
how many equal the physics answer. Truth (world.rule) is never read."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from learner_v015 import NurseryV015U3, S_law, unit_obs  # noqa: E402


def _unit(v):
    n = float(np.linalg.norm(v))
    return v / n if n > 1e-12 else None


class NotebookTwinU3(NurseryV015U3):
    NB_RULE = "centroid"

    def _nb_centroids(self):
        """(unit centroid, n, action) for every labelled memory in the controller's records."""
        out = []
        act = getattr(self, 'mem_action', {}) or {}
        own = getattr(self, 'own_list', {}) or {}
        link = getattr(self, 'link_u', {}) or {}
        if self.committed is not None:
            for w in np.flatnonzero(self.carved & self.committed):
                a = act.get(int(w))
                if a is None:
                    continue
                for U in (own.get(int(w)), link.get(int(w))):
                    if U:
                        c = _unit(np.sum(U, axis=0))
                        if c is not None:
                            out.append((c, len(U), int(a)))
        for d in (getattr(self, 'consol', {}) or {}).values():
            c = d.get('centroid')
            c = _unit(c) if c is not None else None
            if c is not None:
                out.append((c, max(len(d.get('ex', [])), 1), int(d['action'])))
        for p, a, m in zip(getattr(self, 'P_sum', []) or [], getattr(self, 'P_act', []) or [], getattr(self, 'P_mem', []) or []):
            c = _unit(p)
            if c is not None:
                out.append((c, max(len(m), 1), int(a)))
        return out

    def _nb_observations(self):
        """(unit observation, action) for every labelled single observation in the controller's records."""
        out = []
        act = getattr(self, 'mem_action', {}) or {}
        own = getattr(self, 'own_list', {}) or {}
        link = getattr(self, 'link_u', {}) or {}
        if self.committed is not None:
            for w in np.flatnonzero(self.carved & self.committed):
                a = act.get(int(w))
                if a is not None:
                    out += [(u, int(a)) for U in (own.get(int(w)), link.get(int(w))) if U for u in U]
        for d in (getattr(self, 'consol', {}) or {}).values():
            out += [(unit_obs(e[0], e[1]), int(e[2])) for e in d.get('ex', [])]
        for a, m in zip(getattr(self, 'P_act', []) or [], getattr(self, 'P_mem', []) or []):
            out += [(u, int(a)) for u in m]
        out += [(unit_obs(e['cue'], e['mask']), int(e['action'])) for e in (getattr(self, 'archive', []) or [])]
        return out

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        base = np.asarray(super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng))
        C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
        mem = self._nb_centroids() if self.NB_RULE == "centroid" else self._nb_observations()
        if not mem or C.shape[0] != base.shape[0]:
            self.nb_fallback = getattr(self, 'nb_fallback', 0) + int(base.shape[0])
            return base
        U = np.stack([unit_obs(C[i], M[i]) for i in range(C.shape[0])])
        X = np.stack([m[0] for m in mem])
        A = np.array([m[-1] for m in mem])
        score = np.abs(U @ X.conj().T)
        if self.NB_RULE == "centroid":
            score = score - np.array([S_law(m[1]) for m in mem])[None, :]
        out = A[score.argmax(1)]
        self.nb_calls = getattr(self, 'nb_calls', 0) + int(out.shape[0])
        self.nb_agree = getattr(self, 'nb_agree', 0) + int((out == base).sum())
        return out


class NotebookNNTwinU3(NotebookTwinU3):
    NB_RULE = "nn"
