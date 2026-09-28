"""Dev ceiling check (seed 101): supervised EP (target = correct action code) on G2 training combos; held-out accuracy."""
import sys, numpy as np, time
D='/Users/parzival/workspace/foundation-thesis/experiments/lm_core/nursery_gate_v0'
sys.path[:0]=[D+'/w1', D]
import organism_w1 as ow
from learners_w1 import RewardSegEP
from gate_w1 import BODY, evaluate
from world1 import make_factor_world
mode = sys.argv[1]           # 'triad' or 'pair'
eta_T = float(sys.argv[2]); per = int(sys.argv[3])
w = make_factor_world(101, "G2")
org = ow.Organism.grow(ow.Body(**BODY), [101,101], [101,1], triad=(mode=='triad'), t_cap=0.5)
lr = RewardSegEP(eta_T=eta_T)
rng = np.random.default_rng(5)
order=[c for c in w.cues('train') for _ in range(per)]; rng.shuffle(order)
t=time.time()
for i,c in enumerate(order):
    n,m = w.present(c, rng, 1)
    regs = lr._regs(org)
    free, win, mu, resets, cb, mb = lr.search(org, n, m, regs)
    if mu is None: mu = np.zeros(org.N)
    lr.write(org, free, regs[win], cb, mb, w.action_codes[w.rule[c]], +1.0, mu)
    if (i+1) % 160 == 0:
        tr,_ = evaluate(lr, org, w, 'train', 0); te, pte = evaluate(lr, org, w, 'test', 1)
        print(mode, eta_T, i+1, 'train', round(tr,3), 'heldout', round(te,3), 'Tabs', None if org.T is None else round(float(np.abs(org.T).mean()),4), round(time.time()-t), flush=True)
