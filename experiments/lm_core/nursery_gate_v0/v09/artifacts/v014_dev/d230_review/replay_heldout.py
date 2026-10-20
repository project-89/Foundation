import sys
sys.path.insert(0, "/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/review")
from replay_routing import Table, train, eval_routes, purity, make_bandit_world, np
for theta in (0.55, 0.60):
    rows = []
    for seed in range(201, 209):
        w = make_bandit_world(seed)
        tab = Table(theta); train(tab, w, w.cues("A12"), 24, np.random.default_rng([seed, 7]))
        p, mixed = purity(tab)
        ev = eval_routes(tab, w, "A12", 12)
        ok = np.mean([max(tab.owner[r], key=tab.owner[r].get) == c for c, rs in ev.items() for r in rs])
        merges = sum(1 for v in tab.owner.values() if len(v) > 1 and sorted(v.values())[-2] >= 5)
        rows.append((tab.next, p, ok, merges))
    a = np.array(rows, float)
    print(f"theta {theta}: alloc mean {a[:,0].mean():.1f} train-purity mean {a[:,1].mean():.3f} min {a[:,1].min():.3f} eval-route-correct mean {a[:,2].mean():.3f} min {a[:,2].min():.3f} seeds with a >=5-presentation merge {int((a[:,3]>0).sum())}/8")
