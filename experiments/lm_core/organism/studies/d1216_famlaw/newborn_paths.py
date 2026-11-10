"""Each target newborn's first wins after its birth: (class of the context, the action produced, rewarded), and the
class whose answer it held at each; plus the served classes of its target at its birth. usage: newborn_paths.py BIRTH.npz [N]"""
import sys
import numpy as np
z = np.load(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 6
tgt, born, ans, conf, in_use, member = z["tgt"], z["born"], z["ans"], z["conf"], z["in_use"], z["member"]
want = z["want"]; K = int(z["meta"][1])
for i in range(len(tgt)):
    for b in born[i]:
        if b < 0:
            continue
        trial, c, q, w, act, rew, act_out = tgt[i].tolist()
        cls = {int(want[cc, q - K]): cc % 4 for cc in range(K)}
        # served classes at the birth: classes whose answer a sure member holds
        mem = [m for m in np.flatnonzero(member[i] & in_use[i]) if m != b]
        served = sorted({cls.get(int(ans[i, m]), -1) for m in mem if conf[i, m] >= 0.4})
        later = np.flatnonzero((tgt[:, 2] == q) & (np.arange(len(tgt)) > i) & (tgt[:, 3] == b))[:N]
        path = " ".join(f"{tgt[j, 1] % 4}{'+' if tgt[j, 5] else '-'}a{tgt[j, 6]}" for j in later)
        print(f"P{trial / 16:5.1f} t{q} born class {c % 4} (wants a{int(want[c, q - K])}) served {served}: newborn {b:3d} wins "
              f"[class, reward, action]: {path}")
