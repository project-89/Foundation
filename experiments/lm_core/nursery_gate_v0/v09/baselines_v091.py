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
