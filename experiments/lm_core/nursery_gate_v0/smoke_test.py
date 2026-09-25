"""Quick invariants: drift is -dH/dtheta, checkpoint round-trips byte-exactly, EP sign learns."""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from organism import drift, Organism, N_OSC
from learners import EPShared
from world import make_world
rng = np.random.default_rng(0)
K = rng.normal(size=(N_OSC, N_OSC)); K = (K + K.T) / 2; np.fill_diagonal(K, 0)
th = rng.uniform(-np.pi, np.pi, (1, N_OSC))
H = lambda t: -0.5 * np.sum(K * np.cos(t[0][:, None] - t[0][None, :]))
num = np.array([(H(th + e) - H(th - e)) / 2e-6 for e in np.eye(N_OSC)[:, None, :] * 1e-6])
assert np.allclose(drift(th, K)[0], -num, atol=1e-5), "drift != -dH/dtheta"
org = Organism(K=K.copy(), rng=np.random.default_rng(3)); raw = org.checkpoint_bytes()
assert Organism.from_checkpoint(raw).checkpoint_bytes() == raw, "checkpoint not byte-exact"
w = make_world(1); org = Organism(rng=np.random.default_rng(5)); L = EPShared()
cue = 0; r = np.random.default_rng(1)
for _ in range(12):
    n, m = w.present(cue, r, 1); L.episode(org, cue, n, m, w.consequence(cue), w)
n, m = w.present(cue, r, 32)
acc = float(np.mean(L.respond(org, cue, n, m, w) == w.rule[cue]))
print("single-cue acc after 12 EP episodes:", acc); assert acc > 0.6, "EP did not learn one association"
print("SMOKE OK")
# oracle blocks survive a checkpoint round trip with their key types
org = Organism(rng=np.random.default_rng(7)); org.coupling_for(3)[0, 1] = 1.5
back = Organism.from_checkpoint(org.checkpoint_bytes())
assert 3 in back.blocks and back.blocks[3][0, 1] == 1.5, "block keys not restored with their type"
print("BLOCK KEYS OK")
