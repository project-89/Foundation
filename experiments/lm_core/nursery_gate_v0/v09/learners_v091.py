"""v0.9.1 learner (dev): the v0.9 learner (v0.8 two-system + reconsolidation gate, clamp x16) with
  1. CONSISTENCY SLEEP (replaces EP replay + the hand-set kappa_T shrinkage): at each sleep the archive is clustered
     offline by the organism's own sleep-time clustering (v0.8 `_clusters`, split by rewarded action -- every archived
     entry was rewarded, so different actions mean different stimuli) at the DERIVED threshold
     theta* = (sqrt(pi/4d) + f R0(kappa)^2) / 2 (DERIVATION_MAP D2; d = 16 sites, kappa = W1's cue noise, f = observed
     fraction); each cluster b accumulates the Hebbian target correlation A_b = sum_e code(a_e) (x) conj(z_j z_k) over its
     literal archived cues (unobserved pairs = 0 = abstain); an organ entry is kept iff its evidence-weighted cross-cluster
     phase coherence exceeds rho*(N_eff) (DERIVATION_MAP D1; Lean ConsistencyThreshold); the organ is written as
     T = s_T * mask * mean_b(A_b / max|A_b|), s_T = 0.1 (the magnitude trained organs reach, T3). Optional cold commit.
  2. READS: "organ_gated" (registers quenched AND disconnected: D14); "fam_gated" (a FAMILIAR register -- key match >=
     theta_protect -- answers with the organ off, otherwise the gated organ answers: registers memorize, the organ
     generalizes); "vote_fam_gated" (v0.8's vote_fam with the gated organ pathway)."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "v08"), os.path.join(os.path.dirname(HERE), "two_system")]
import learners_v08 as LV  # noqa: E402
from gate_v09 import TwoSystemV09  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from organism_w1 import IU, JU, L, decode, init_state, langevin, project_T  # noqa: E402
from scipy_free_bessel import iv_ratio  # noqa: E402

D_SITES, KAPPA_WORLD, F_OBS = 16, 4.0, 2.0 / 3.0
THETA_STAR = 0.5 * (np.sqrt(np.pi / (4 * D_SITES)) + F_OBS * iv_ratio(1, KAPPA_WORLD) ** 2)
S_T = 0.1


def rho_star(n):
    return 0.5 * (1.0 + np.sqrt((n - 1) ** 2 + 1) / n)


def cluster_buckets(archive, theta=THETA_STAR):
    out = []
    for a in sorted({e["action"] for e in archive}):
        grp = [e for e in archive if e["action"] == a]
        out += [[grp[i] for i in g] for g in LV._clusters(grp, theta)]
    return out


def consistency_organ(buckets, codes):
    """Returns (mask, mean): the kept entries and the cluster-balanced normalized Hebbian estimate."""
    shape = (codes.shape[1], len(IU))
    if len(buckets) < 2:
        return np.zeros(shape, bool), np.zeros(shape, complex)
    A, n = [], []
    for g in buckets:
        Z = np.stack([np.where(e["mask"], np.exp(1j * e["cue"]), 0.0) for e in g])
        Y = np.stack([np.exp(1j * codes[e["action"]]) for e in g])
        A.append(Y.T @ np.conj(Z[:, IU] * Z[:, JU])); n.append(len(g))
    A = np.stack(A); n = np.array(n, float)[:, None, None]
    obs = np.abs(A) > 1e-12
    U = np.where(obs, A / np.maximum(np.abs(A), 1e-300), 0)
    W = (n * obs).sum(axis=0)
    C = np.abs((n * U).sum(axis=0)) / np.maximum(W, 1e-300)
    Neff = W ** 2 / np.maximum((n ** 2 * obs).sum(axis=0), 1e-300)
    mask = C > np.where(Neff >= 2, rho_star(np.maximum(Neff, 2)), 2.0)
    mean = (A / np.maximum(np.abs(A).reshape(len(A), -1).max(axis=1), 1e-300)[:, None, None]).mean(axis=0)
    return mask, mean


class TwoSystemV091(TwoSystemV09):
    cold_commit = True

    def sleep(self, org, world):
        if self.frozen or self.replay == "none" or org.T is None or not self.archive:
            return
        codes = world.action_codes
        before = self.slow_accuracy(org, codes)
        T0 = org.T.copy()
        buckets = cluster_buckets(self.archive)
        if self.replay == "random":                      # consolidation control: archived actions shuffled
            rng = np.random.default_rng(int(org.rng.integers(2**63)))
            buckets = [[dict(e, action=int(rng.integers(4))) for e in g] for g in buckets]
        mask, mean = consistency_organ(buckets, codes)
        Tm = np.where(mask, mean, 0)
        mx = np.abs(Tm).max()
        org.T = project_T(S_T * Tm / mx if mx > 0 else Tm, org.t_cap, org.t_scope)
        after = self.slow_accuracy(org, codes)
        accepted = (not self.cold_commit) or after >= before - getattr(self, "commit_tol", 0.0)
        if not accepted:
            org.T = T0
        self.sleep_log.append((bool(accepted), before, after, len(self.archive)))
        self.diag = getattr(self, "diag", []) + [{"buckets": len(buckets), "mask": int(mask.sum()), "accepted": bool(accepted)}]

    def _gated_settle(self, org, rng, w0, cue_r, mask_r):
        H = np.arange(org.N)[org.body.hidden]
        q = np.zeros(org.N); q[H] -= self.quench
        C0 = org.C; C = org.C.copy(); C[H, :] = 0; C[:, H] = 0; org.C = C
        try:
            fin, _ = langevin(w0, org, rng, org.phys.query_steps, cue_r, mask_r, mu_extra=q)
        finally:
            org.C = C0
        return fin

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        pol = getattr(self, "read_policy", "organ_gated")
        if pol not in ("organ_gated", "fam_gated", "vote_fam_gated"):
            return TwoSystemV09.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        codes = world.action_codes
        rng = org.rng if rng is None else rng
        cue_r = np.repeat(np.atleast_2d(cue), reps, axis=0)
        mask_r = np.repeat(np.atleast_2d(mask), reps, axis=0)
        n = cue_r.shape[0]
        w0 = init_state(rng, n, org.N)
        s_o = LV._mouth_scores(self._gated_settle(org, rng, w0, cue_r, mask_r), codes)
        if pol == "organ_gated" or self.committed is None:
            return s_o.argmax(axis=1)
        regs = self._regs(org)
        carved = np.flatnonzero(self.carved)
        best, mbest = np.full(n, -1), np.zeros(n)
        if carved.size:
            for i in range(n):
                m = np.array([self.key_match(org, cue_r[i:i + 1], mask_r[i:i + 1], regs[w]) for w in carved])
                best[i], mbest[i] = carved[int(m.argmax())], m.max()
        s_r = np.zeros_like(s_o)
        has = best >= 0
        for w in np.unique(best[has]):
            rows = np.flatnonzero(best == w)
            with organ_off(org):
                fin_r, _ = langevin(w0[rows], org, rng, org.phys.query_steps, cue_r[rows], mask_r[rows],
                                    mu_extra=self.engage(org, regs, w))
            s_r[rows] = LV._mouth_scores(fin_r, codes)
        strong = has & (mbest >= self.theta_protect)
        use_r = strong if pol == "fam_gated" else strong | (has & (s_r.max(axis=1) > s_o.max(axis=1)))
        return np.where(use_r, s_r.argmax(axis=1), s_o.argmax(axis=1))
