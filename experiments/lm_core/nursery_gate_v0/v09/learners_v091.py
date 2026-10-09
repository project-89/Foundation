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


class TwoSystemV091Heb(TwoSystemV09):
    """Dev D15c variant (rule organ ONLY, written by the consistency sleep; kept for reproducibility)."""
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


N_PROTO_MAX = 32          # storage bound for the prototype table (accounted in the equal-bytes budget; dev max 25)


def unit_obs(cue, mask):
    u = np.where(mask, np.exp(1j * cue), 0.0)
    return u / max(np.linalg.norm(u), 1e-12)


class TwoSystemV091(TwoSystemV09):
    """THE v0.9.1 CANDIDATE (dev D17b): complementary learning systems by ARBITRATION.
    Memorizer: T_dense = v0.9's EP-learned organ (v0.9 sleep unchanged; org.T holds it during training and answering
    familiar cues). Generalizer: T_rule = the derived consistency organ (cluster_buckets at THETA_STAR,
    consistency_organ, scale S_T; recomputed from the archive at each sleep; no cold commit). Familiarity: a persistent
    prototype table (archived rewarded cues absorbed at sleep into the best same-action prototype at |cos| >= THETA_STAR,
    else a new one up to N_PROTO_MAX; never evicted) with the ARCHIVE-DERIVED threshold theta_fam = (median
    member-to-own-prototype match + max match between prototypes of different actions) / 2. Read (gated: registers
    quenched and disconnected): familiar -> T_dense coupled; novel -> T_rule coupled, unless the rule system holds no
    drive for the presentation (T_rule empty or no rule entry observed: the rule system ABSTAINS) -> T_dense.
    The read uses sleep-time state only (never the archive)."""

    def _init_v091(self):
        self.P_sum, self.P_act, self.P_mem, self.P_unit, self.theta_fam = [], [], [], None, np.inf
        self.T_rule, self.diag, self.fam_log = None, [], []

    def _absorb(self):
        for e in self.archive:
            if e.get("_abs"):
                continue
            e["_abs"] = True
            u = unit_obs(e["cue"], e["mask"]); a = e["action"]
            best, bi = -1.0, -1
            for i, (p, pa) in enumerate(zip(self.P_sum, self.P_act)):
                if pa == a:
                    s = abs(np.vdot(p / max(np.linalg.norm(p), 1e-12), u))
                    if s > best:
                        best, bi = s, i
            if best < THETA_STAR and len(self.P_sum) < N_PROTO_MAX:
                self.P_sum.append(u.copy()); self.P_act.append(a); self.P_mem.append([u])
            elif bi >= 0:
                self.P_sum[bi] = self.P_sum[bi] + u; self.P_mem[bi].append(u)
        P = [p / max(np.linalg.norm(p), 1e-12) for p in self.P_sum]
        self.P_unit = np.stack(P) if P else None
        self.theta_fam = np.inf
        if len(P) >= 2:
            selfm = np.median([abs(np.vdot(P[b], u)) for b in range(len(P)) for u in self.P_mem[b]])
            X = [abs(np.vdot(P[a], P[b])) for a in range(len(P)) for b in range(a + 1, len(P)) if self.P_act[a] != self.P_act[b]]
            if X:
                self.theta_fam = 0.5 * (selfm + max(X))

    def sleep(self, org, world):
        if self.frozen or self.replay == "none" or org.T is None or not self.archive:
            return
        LV._sleep_v08(self, org, world)
        self._absorb()
        buckets = cluster_buckets(self.archive)
        if self.replay == "random":
            rng = np.random.default_rng(int(org.rng.integers(2**63)))
            buckets = [[dict(e, action=int(rng.integers(4))) for e in g] for g in buckets]
        mask, mean = consistency_organ(buckets, world.action_codes)
        Tm = np.where(mask, mean, 0); mx = np.abs(Tm).max()
        self.T_rule = S_T * Tm / mx if mx > 0 else Tm
        self.diag.append({"mask": int(mask.sum()), "protos": len(self.P_sum), "theta_fam": round(float(self.theta_fam), 4)})

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        codes = world.action_codes
        rng = org.rng if rng is None else rng
        cue_r = np.repeat(np.atleast_2d(cue), reps, axis=0); mask_r = np.repeat(np.atleast_2d(mask), reps, axis=0)
        n = cue_r.shape[0]
        w0 = init_state(rng, n, org.N)
        fam = np.zeros(n, bool)
        if self.P_unit is not None:
            U = np.stack([unit_obs(cue_r[i], mask_r[i]) for i in range(n)])
            fam = np.abs(U @ self.P_unit.conj().T).max(axis=1) >= self.theta_fam
        T_rule = self.T_rule
        if T_rule is None or not np.abs(T_rule).any():
            fam[:] = True
        else:
            Z = np.where(mask_r, np.exp(1j * cue_r), 0.0)
            fam |= np.abs((Z[:, IU] * Z[:, JU]) @ T_rule.T).sum(axis=1) <= 1e-12
        out = np.zeros(n, int)
        T_dense = org.T
        try:
            for sel, T in ((fam, T_dense), (~fam, T_rule)):
                rows = np.flatnonzero(sel)
                if rows.size:
                    org.T = T
                    out[rows] = LV._mouth_scores(self._gated_settle(org, rng, w0[rows], cue_r[rows], mask_r[rows]), codes).argmax(axis=1)
        finally:
            org.T = T_dense
        self.fam_log.append(float(fam.mean()))
        return out


TwoSystemV091._gated_settle = TwoSystemV091Heb._gated_settle      # shared gated read (D14)
