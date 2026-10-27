import numpy as np, sys
T = sys.argv[1]
for s in (353, 356, 354, 358):
    z = np.load(f"{T}/timing_{s}.npz"); race, write, meta, slot = z["race"], z["write"], z["meta"], z["slot"]
    for i, m in enumerate(meta[:, 3]):
        race[i, slot == m] = 0                            # the race as the winner hears it (own row out)
    out = []
    for t in (2, 3):
        P_ = (meta[:, 1] == 0) & (meta[:, 2] == t); Q_ = (meta[:, 1] == 1) & (meta[:, 2] == t)
        if P_.sum() < 5 or Q_.sum() < 5:
            continue
        D = race[P_].mean(0) - race[Q_].mean(0)             # what tells P from Q at the race
        for name, src in (("write", write), ("race", race)):
            for own, oth in ((P_, Q_), (Q_, P_)):
                M = src[own].mean(0); Mh = M / np.linalg.norm(M)
                gap = np.real(np.vdot(Mh, race[own].mean(0) - race[oth].mean(0)))
                out.append((name, t, gap))
        # per-trial: share of each snapshot's power along the race's P-Q direction
        Dh = D / np.linalg.norm(D)
        sr = np.mean([abs(np.vdot(Dh, x)) ** 2 / np.vdot(x, x).real for x in race[P_ | Q_]])
        sw = np.mean([abs(np.vdot(Dh, x)) ** 2 / np.vdot(x, x).real for x in write[P_ | Q_]])
        out.append(("share", t, (sr, sw)))
    g = {k: [o[2] for o in out if o[0] == k] for k in ("write", "race")}
    sh = [o[2] for o in out if o[0] == "share"]
    print(f"seed {s}: n {len(meta)} | row learned at the write: own-minus-other gap {np.mean(g['write']):.3f} | "
          f"row learned at the race: {np.mean(g['race']):.3f} | efficiency {np.mean(g['write'])/np.mean(g['race']):.2f} | "
          f"share of power on the P-Q direction: race {np.mean([a for a, b in sh]):.3f}, write {np.mean([b for a, b in sh]):.3f}")
