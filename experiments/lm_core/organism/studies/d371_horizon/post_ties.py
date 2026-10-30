"""Post hoc (development): per target trial, the target's slots (slots that answered this target at evaluation), how
many reach the full lift (match >= bar + ramp), whether a right-action slot is lifted, and who answered."""
import glob, re, sys
import numpy as np
for p in sorted(glob.glob(sys.argv[1] + "/T_d*_*.npz"), key=lambda p: tuple(map(int, re.findall(r"T_d(\d+)_(\d+)", p)[0]))):
    z = np.load(p); reg, act, right, tgt, cls, match = z["reg"], z["act"], z["right"], z["tgt"], z["cls"], z["match"]
    bar, ramp = float(z["gain_bar"]), float(z["gain_ramp"]); full = bar + ramp
    # each slot's action for each target (its most common answer there) and whether that action is right for a class
    slot_act = {}
    for m in np.unique(reg):
        for t in np.unique(tgt):
            sel = (reg == m) & (tgt == t)
            if sel.any():
                slot_act[(m, t)] = np.bincount(act[sel]).argmax()
    # the right action per (target, class), from the trials answered right
    good = {}
    for t in np.unique(tgt):
        for k in range(4):
            sel = (tgt == t) & (cls == k) & (right > 0)
            if sel.any():
                good[(t, k)] = np.bincount(act[sel]).argmax()
    n_full, right_lifted, wrong_lifted, none_right = [], 0, 0, 0
    tie_wrong = 0
    for i in range(len(reg)):
        t, k = tgt[i], cls[i]
        slots = [m for (m, tt) in slot_act if tt == t]
        lifted = [m for m in slots if match[i, m] >= full]
        n_full.append(len(lifted))
        ok = [m for m in lifted if (t, k) in good and slot_act[(m, t)] == good[(t, k)]]
        if ok:
            right_lifted += 1
            if not right[i]:
                tie_wrong += 1
        else:
            none_right += 1
    n = len(reg)
    print(f"{p.split('/')[-1]}: targets {right.mean():.2f}; target slots fully lifted per trial: mean {np.mean(n_full):.2f}"
          f" (0: {np.mean(np.array(n_full)==0):.2f}, 1: {np.mean(np.array(n_full)==1):.2f}, 2+: {np.mean(np.array(n_full)>=2):.2f});"
          f" a right slot fully lifted on {right_lifted/n:.2f} (yet answered wrong on {tie_wrong/n:.2f}); no right slot lifted on {none_right/n:.2f}")
