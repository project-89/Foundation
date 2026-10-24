"""d280 probe: what carries the previous winner through the gap? On a screen-trained body read physically: read cue A
(its home lights), then run the gap and the next competition (cue B) step by step, recording the amplitudes of A's
home (the incumbent) and B's home, and the sensory free sites' alignment with each key."""
import os, sys, pickle
os.environ.setdefault("NURSERY_WIDTH", "64")
sys.path[:0] = [os.path.abspath("../../../.."), os.path.abspath("../../../../lm_core/nursery_gate_v0")]
import numpy as np
import measure as M
from lm_core.organism import organism as O, keys as K
from world1 import make_bandit_world
seed, n = 101, 24
world = make_bandit_world(seed, n_ladder_max=96)
org = pickle.load(open(os.path.expanduser(f"~/workspace/foundation-runs/d280_bodies/screen_A24_{seed}_final.pkl"), "rb"))
view = M.physical_view(org)
body = view.body
full = np.ones(body.width, bool)
home = {c: M.home_register(view, world.cue_codes[c]) for c in world.cues("A24")}
inner = [abs(body.C[body.register_units(r)[0], body.register_units(r)[1]]) for r in set(home.values())]
spare = [abs(body.C[body.register_units(r)[0], body.register_units(r)[1]]) for r in range(body.registers) if not view.filing.in_use[r]][:50]
print("inner bond |C[u0,u1]|: trained mean %.3f max %.3f; spare mean %.3f" % (np.mean(inner), np.max(inner), np.mean(spare)))
rng = np.random.default_rng(5)
def amp(state, r):
    return float(np.abs(state[0, body.register_units(r)]).mean())
for a, b in [(0, 1), (2, 3), (5, 6), (10, 11)]:
    ca, ma = world.present(a, rng, 1)
    cb, mb = world.present(b, rng, 1)
    view.respond(ca[0], ma[0], learn=False, rng=rng)
    ha, hb = home[a], home[b]
    s = view.substrate
    s.mouth_hidden_scale = O.ENCODING_SCALE
    print(f"cue {a} -> {b}: after read A: inc {amp(s.state, ha):.3f} homeB {amp(s.state, hb):.3f}")
    gap = s.run(O.GAP, excitability_offset=view._gap_offset(), rng=rng, record_every=10)
    print("   gap  (every 10 steps) inc:", " ".join(f"{np.abs(x[0, body.register_units(ha)]).mean():.3f}" for x in gap),
          "| sensory amp", f"{np.abs(gap[-1][0, :body.width]).mean():.3f}")
    win = s.run(60, cb[0][None], mb[0][None], rng=rng, record_every=3)
    print("   onset (every 3 steps) inc:", " ".join(f"{np.abs(x[0, body.register_units(ha)]).mean():.2f}" for x in win))
    print("   onset (every 3 steps) hB :", " ".join(f"{np.abs(x[0, body.register_units(hb)]).mean():.2f}" for x in win))
    ffree = ~mb[0]
    st = win[-1][0, :body.width]
    for name, r in (("inc", ha), ("homeB", hb)):
        key = body.C[body.register_units(r)[0], :body.width]
        al = np.abs(np.vdot(key[ffree], st[ffree])) / (np.linalg.norm(key[ffree]) * np.linalg.norm(st[ffree]) + 1e-12)
        print(f"   free-site alignment with {name} key at step 60: {al:.3f}")
    s.mouth_hidden_scale = 1.0
