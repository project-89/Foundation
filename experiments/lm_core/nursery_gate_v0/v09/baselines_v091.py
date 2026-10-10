"""Strong TRAINED digital baselines for v0.9.1 (Michael 2026-10-09: "add strong trained baseline").
Same feedback as the organism and the W1 baselines: on each episode the learner sees one noisy masked cue, chooses one
of 4 actions, and receives only success/failure (never the correct action). Same W1 harness interface as
w1/baselines_w1.py (episode / respond / log / state), no organism.
  MLPPolicy       general-purpose learner on the raw masked cue x = [m cos th, m sin th, m] (48 inputs), one tanh hidden
                  layer, 4 outputs.
  PairPolicy      linear policy on the Re/Im of the 120 observed PAIR PRODUCTS z_j z_k (240 + bias): the organ's own
                  representational class (the G2 rule (f1 + f2) mod 4 is EXACTLY linear in these features).
Learning rules (chosen on dev seeds, favouring the baselines): "reinforce" (softmax policy gradient with a running
baseline, as w1's reservoir) or "qreg" (per-action success-probability regression, sigmoid + cross-entropy on the
chosen action, softmax(Q/temp) exploration). Greedy argmax at evaluation."""
import numpy as np

IU, JU = np.triu_indices(16, 1)


def observed(cue, mask):
    return np.where(mask, np.exp(1j * cue), 0.0)


def raw_feats(cue, mask):
    m = mask.astype(float)
    return np.concatenate([m * np.cos(cue), m * np.sin(cue), m], axis=1)


def pair_feats(cue, mask):
    z = np.where(mask, np.exp(1j * cue), 0.0)
    p = z[:, IU] * z[:, JU]
    return np.concatenate([p.real, p.imag, np.ones((cue.shape[0], 1))], axis=1)


class _Policy:
    native = False

    def __init__(self, rule="qreg", lr=0.1, temp=0.25, frozen=False, seed=0):
        self.rule, self.lr, self.temp, self.frozen = rule, lr, temp, frozen
        self.rng = np.random.default_rng(seed)
        self.baseline = 0.25
        self.log = []

    def _act_probs(self, z):
        if self.rule == "reinforce":
            p = np.exp(z - z.max()); return p / p.sum()
        q = 1.0 / (1.0 + np.exp(-z)); s = np.exp((q - q.max()) / self.temp); return s / s.sum()

    def _grad_out(self, z, p, a, r):
        g = np.zeros(4)
        if self.rule == "reinforce":
            g = -p * (float(r) - self.baseline); g[a] += (float(r) - self.baseline)
            self.baseline += 0.01 * (float(r) - self.baseline)
        else:
            q = 1.0 / (1.0 + np.exp(-z[a])); g[a] = float(r) - q          # d log-likelihood / d logit
        return g

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        x = self.feats(cue, mask)[0]
        z, cache = self.forward(x)
        p = self._act_probs(z)
        a = int(self.rng.choice(4, p=p))
        r = bool(reward_fn(a))
        if not self.frozen:
            self.backward(x, cache, self._grad_out(z, p, a, r))
        self.log.append((int(cue_idx), a, int(r)))
        return a, r

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        X = self.feats(np.atleast_2d(cue), np.atleast_2d(mask))
        return np.array([int(np.argmax(self.forward(x)[0])) for x in X])

    def state(self):
        return {"params": self.n_params(), "bytes": 8 * self.n_params()}


class PairPolicy(_Policy):
    name = "pair-product linear policy"

    def __init__(self, **kw):
        super().__init__(**kw)
        self.W = np.zeros((4, 241))

    def feats(self, cue, mask):
        return pair_feats(cue, mask)

    def forward(self, x):
        return self.W @ x, None

    def backward(self, x, cache, g):
        self.W += self.lr * np.outer(g, x) / np.sqrt(len(x))

    def n_params(self):
        return self.W.size


class MLPPolicy(_Policy):
    name = "MLP policy"

    def __init__(self, hidden=64, **kw):
        super().__init__(**kw)
        r = np.random.default_rng(kw.get("seed", 0) + 7)
        self.W1 = r.standard_normal((hidden, 48)) / np.sqrt(48); self.b1 = np.zeros(hidden)
        self.W2 = r.standard_normal((4, hidden)) / np.sqrt(hidden) * 0.1; self.b2 = np.zeros(4)

    def feats(self, cue, mask):
        return raw_feats(cue, mask)

    def forward(self, x):
        h = np.tanh(self.W1 @ x + self.b1)
        return self.W2 @ h + self.b2, h

    def backward(self, x, h, g):
        gh = (self.W2.T @ g) * (1 - h * h)
        self.W2 += self.lr * np.outer(g, h); self.b2 += self.lr * g
        self.W1 += self.lr * np.outer(gh, x); self.b1 += self.lr * gh

    def n_params(self):
        return self.W1.size + self.b1.size + self.W2.size + self.b2.size


class TwinConsistency:
    """The FAIR reward-only digital twin of the v0.9.1 algorithm (DERIVATION_MAP D1/D2; dev twin_fair2 "weighted").
    No cue identity: rewarded episodes are bucketed by online leader clustering of the observed cue (same rewarded action,
    |cos| >= theta* = learners_v091.THETA_STAR, else a new cluster); each cluster accumulates the Hebbian target correlation
    code(a) (x) conj(z_j z_k); the organ is the consistency projection (evidence-weighted, rho*(N_eff), unobserved entries
    abstain), recomputed every `every` episodes (dev: 160 = one W1 day for 10 cues). Acts by softmax(mouth scores / 0.1).
    memory=True adds the digital analogue of the organism's registers: a cue whose best |cos| to a rewarded archived
    episode is >= theta_fam (the organism's theta_protect 0.70) is answered by that episode's action (lookup memory);
    otherwise the organ answers. Same feedback, budget and interface as every other arm."""
    native = False

    def __init__(self, memory=True, theta=None, theta_fam=0.70, every=160, temp=0.1, frozen=False, seed=0):
        import learners_v091 as L91
        self.L91 = L91
        self.theta = L91.THETA_STAR if theta is None else theta
        self.memory, self.theta_fam, self.every, self.temp, self.frozen = memory, theta_fam, every, temp, frozen
        self.name = "twin-consistency" + ("+memory" if memory else "")
        self.rng = np.random.default_rng(seed)
        self.protos, self.acts, self.accs, self.ns = [], [], [], []
        self.mem_u, self.mem_a = [], []
        self.T = None
        self.k = 0
        self.log = []

    def _organ(self):
        L91 = self.L91
        live = [i for i in range(len(self.accs)) if np.abs(self.accs[i]).sum() > 0]
        if len(live) < 2:
            return np.zeros_like(self.accs[0]) if self.accs else None
        A = np.stack([self.accs[i] for i in live]); n = np.array([self.ns[i] for i in live], float)[:, None, None]
        obs = np.abs(A) > 1e-12
        U = np.where(obs, A / np.maximum(np.abs(A), 1e-300), 0)
        W = (n * obs).sum(axis=0)
        C = np.abs((n * U).sum(axis=0)) / np.maximum(W, 1e-300)
        Neff = W ** 2 / np.maximum((n ** 2 * obs).sum(axis=0), 1e-300)
        M = C > np.where(Neff >= 2, L91.rho_star(np.maximum(Neff, 2)), 2.0)
        mean = (A / np.maximum(np.abs(A).reshape(len(A), -1).max(axis=1), 1e-300)[:, None, None]).mean(axis=0)
        return np.where(M, mean, 0)

    def _scores(self, x, codes):
        if self.T is None or not np.abs(self.T).any():
            return np.ones(4)
        d = self.T @ x
        return np.abs(np.mean(np.exp(1j * (np.angle(d)[None, :] - codes)), axis=1))

    def _mem(self, u):
        if not self.memory or not self.mem_u:
            return None
        s = np.abs(np.stack(self.mem_u).conj() @ u)
        i = int(s.argmax())
        return self.mem_a[i] if s[i] >= self.theta_fam else None

    def _act(self, cue1, mask1, codes, greedy, rng):
        u = observed(cue1, mask1); u = u / max(np.linalg.norm(u), 1e-12)
        a = self._mem(u)
        if a is not None:
            return a, u
        z = np.where(mask1, np.exp(1j * cue1), 0.0); x = z[IU] * z[JU]
        sc = self._scores(x, codes)
        if greedy:
            return int(sc.argmax()), u
        p = np.exp((sc - sc.max()) / self.temp); p /= p.sum()
        return int(rng.choice(4, p=p)), u

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        codes = world.action_codes
        a, u = self._act(cue[0], mask[0], codes, False, self.rng)
        r = bool(reward_fn(a))
        if r and not self.frozen:
            best, bi = -1.0, -1
            for i, (pv, ac) in enumerate(zip(self.protos, self.acts)):
                if ac == a:
                    s = abs(np.vdot(pv / max(np.linalg.norm(pv), 1e-12), u))
                    if s > best:
                        best, bi = s, i
            if best < self.theta:
                self.protos.append(u.copy()); self.acts.append(a)
                self.accs.append(np.zeros((codes.shape[1], len(IU)), complex)); self.ns.append(0); bi = len(self.accs) - 1
            else:
                self.protos[bi] = self.protos[bi] + u
            z = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
            self.accs[bi] += np.exp(1j * codes[a])[:, None] * np.conj(z[IU] * z[JU])[None, :]; self.ns[bi] += 1
            if self.memory:
                self.mem_u.append(u); self.mem_a.append(a)
        self.k += 1
        if not self.frozen and self.k % self.every == 0:
            self.T = self._organ()
        self.log.append((int(cue_idx), a, int(r)))
        return a, r

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        if not self.frozen and self.accs:
            self.T = self._organ()
        C, M = np.atleast_2d(cue), np.atleast_2d(mask)
        return np.array([self._act(C[i], M[i], world.action_codes, True, None)[0] for i in range(C.shape[0])])

    def state(self):
        n = (0 if self.T is None else 2 * int(np.count_nonzero(self.T))) + 2 * 16 * len(self.mem_u)
        return {"params": n, "bytes": 8 * n}


class TwinAdaptive(TwinConsistency):
    """TwinConsistency with familiarity judged against CLUSTER PROTOTYPES at the ARCHIVE-DERIVED threshold
    theta_fam = (median member-to-own-prototype match + max match between prototypes of DIFFERENT rewarded actions) / 2
    (dev_twin_famadaptive.log; the same rule the organism uses). memory=False = the rule organ alone (twin-rule)."""

    def __init__(self, **kw):
        super().__init__(**kw)
        self.members = []
        self._thr = None

    def _fam_threshold(self):
        P = [p / max(np.linalg.norm(p), 1e-12) for p in self.protos]
        if len(P) < 2:
            return np.inf, P
        selfm = np.median([abs(np.vdot(P[b], u)) for b in range(len(P)) for u in self.members[b]])
        X = [abs(np.vdot(P[a], P[b])) for a in range(len(P)) for b in range(a + 1, len(P)) if self.acts[a] != self.acts[b]]
        return (0.5 * (selfm + max(X)) if X else np.inf), P

    def _mem(self, u):
        if not self.memory or not self.protos:
            return None
        if self._thr is None:
            self._thr = self._fam_threshold()
        th, P = self._thr
        s = np.abs(np.stack(P).conj() @ u)
        i = int(s.argmax())
        return self.acts[i] if s[i] >= th else None

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        codes = world.action_codes
        a, u = self._act(cue[0], mask[0], codes, False, self.rng)
        r = bool(reward_fn(a))
        if r and not self.frozen:
            best, bi = -1.0, -1
            for i, (pv, ac) in enumerate(zip(self.protos, self.acts)):
                if ac == a:
                    s = abs(np.vdot(pv / max(np.linalg.norm(pv), 1e-12), u))
                    if s > best:
                        best, bi = s, i
            if best < self.theta:
                self.protos.append(u.copy()); self.acts.append(a); self.members.append([u])
                self.accs.append(np.zeros((codes.shape[1], len(IU)), complex)); self.ns.append(0); bi = len(self.accs) - 1
            else:
                self.protos[bi] = self.protos[bi] + u; self.members[bi].append(u)
            z = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
            self.accs[bi] += np.exp(1j * codes[a])[:, None] * np.conj(z[IU] * z[JU])[None, :]; self.ns[bi] += 1
            self._thr = None
        self.k += 1
        if not self.frozen and self.k % self.every == 0:
            self.T = self._organ()
        self.log.append((int(cue_idx), a, int(r)))
        return a, r

    def state(self):
        n = (0 if self.T is None else 2 * int(np.count_nonzero(self.T))) + 2 * 16 * len(self.protos)
        return {"params": n, "bytes": 8 * n}


class TwinL1(TwinConsistency):
    """A SPARSE DIGITAL LEARNER (Review v0.9.1 P2-3): reward-only, no clusters, no consistency rule. A pooled
    reward-gated correlation (chosen action code x conj(pair products)) projected by a row-relative SOFT THRESHOLD at
    lam = 3 x the row mean magnitude (dev-tuned: lam 2 / 3 / 5 gave G2 0.63 / 0.94 / collapse;
    DERIVATION_MAP strong-baseline section), every `every` episodes. Acts by softmax(mouth scores / temp)."""

    def __init__(self, lam=3.0, **kw):
        kw.setdefault("memory", False)
        super().__init__(**kw)
        self.name = "twin-l1"
        self.lam, self.acc = lam, None

    def _organ(self):
        if self.acc is None or self.k == 0:
            return None
        A = self.acc / self.k
        thr = self.lam * np.abs(A).mean(axis=1, keepdims=True); mag = np.abs(A)
        return np.where(mag > thr, A * (1 - thr / np.maximum(mag, 1e-300)), 0)

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        codes = world.action_codes
        a, u = self._act(cue[0], mask[0], codes, False, self.rng)
        r = bool(reward_fn(a))
        if r and not self.frozen:
            z = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
            x = np.exp(1j * codes[a])[:, None] * np.conj(z[IU] * z[JU])[None, :]
            self.acc = x if self.acc is None else self.acc + x
        self.k += 1
        if not self.frozen and self.k % self.every == 0:
            self.T = self._organ()
        self.log.append((int(cue_idx), a, int(r)))
        return a, r

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        if not self.frozen and self.acc is not None:
            self.T = self._organ()
        C, M = np.atleast_2d(cue), np.atleast_2d(mask)
        return np.array([self._act(C[i], M[i], world.action_codes, True, None)[0] for i in range(C.shape[0])])
