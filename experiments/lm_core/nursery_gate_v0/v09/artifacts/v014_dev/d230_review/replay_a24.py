import sys
sys.path.insert(0, "/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/review")
from replay_routing import Table, train, eval_routes, purity, make_bandit_world, np
for seed in (101, 102, 103, 104):
    w = make_bandit_world(seed)
    tab = Table(0.55); train(tab, w, w.cues("A24"), 24, np.random.default_rng([seed, 7]))
    ev = eval_routes(tab, w, "A24", 24)
    live = {r for r, v in tab.owner.items() if v}
    ok = np.mean([(r in tab.owner and tab.owner[r] and max(tab.owner[r], key=tab.owner[r].get) == c) for c, rs in ev.items() for r in rs])
    print(f"seed {seed} A24 alloc {tab.next} recycled {tab.recycled} eval routed to a register whose current tenant-majority is the cue: {ok:.3f}")
