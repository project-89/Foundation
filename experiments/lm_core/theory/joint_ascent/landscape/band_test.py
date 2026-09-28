"""Band test: two synced 6-cliques, both bridges at tiny k0; set the inter-module lag by hand and evolve.
Prediction: bridges decay (pruned state stable, lag frozen) iff cos(lag) < 4/r, i.e. lag > 54.7 deg at r = 6.92."""
import numpy as np
from landscape_map import graph, field, R
n, E, mod = graph([6, 6], [((0, 0), (1, 0)), ((0, 3), (1, 3))])
bridge = np.array([mod[a] != mod[b] for a, b in E])
k_intra = 2.75   # near the intra-module CLR fixed point (from the sync runs)
for k0 in (1e-3, 1e-2):
    print(f"bridge k0 = {k0}")
    for lag in (30, 45, 50, 54, 56, 60, 70, 90, 120, 150):
        th = np.where(mod == 1, np.radians(lag), 0.0).astype(float)
        k = np.where(bridge, k0, k_intra)
        dt = 0.05
        for _ in range(int(600 / dt)):
            a1 = field(th, k, E); a2 = field(th + dt/2*a1[0], k + dt/2*a1[1], E)
            a3 = field(th + dt/2*a2[0], k + dt/2*a2[1], E); a4 = field(th + dt*a3[0], k + dt*a3[1], E)
            th = th + dt/6*(a1[0]+2*a2[0]+2*a3[0]+a4[0]); k = k + dt/6*(a1[1]+2*a2[1]+2*a3[1]+a4[1])
        final_lag = np.degrees(abs(np.angle(np.exp(1j*(th[6]-th[0])))))
        print(f"  start lag {lag:3d} deg (cos {np.cos(np.radians(lag)):.3f} vs 4/r {4/R:.3f}): final bridge k {k[bridge].max():.2e}, final lag {final_lag:6.1f} -> {'REGROWS/syncs' if k[bridge].max() > k0 else 'stays pruned'}")
