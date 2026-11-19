"""11.314: the lower stop of a planted band, predicted at sizes and temperatures never run; and the unfinished bands
of 11.312 let run on. The cells, the parents and the job lists, written BEFORE any run of this study.
usage: make_predict.py lists DIR            writes jobs_1.txt .. jobs_7.txt into DIR
       make_predict.py parents DIR PREV     writes the planted parents into DIR and copies there, as cont_NAME.npz,
                                            the final states of 11.312's runs that are let run on (PREV = its out)
       make_predict.py pred                 prints the predicted widths from the threshold rule (pred_edge.json)
The lattice, its rule, its numbers and the planted band are 11.312's (make_planted.band and form_hebb2.py, both
unchanged and imported from their own folders): K 1.5, eta 0.01, dt 0.02, floor arm, T = f x 1.3702.
Cells (two fresh streams of noise, 83 and 84):
  size      nominal 1.00: side 32 planted at 5 and 9 rows of bonds, side 64 at 13 and 21 (3,600 learning times at
            side 64, 2,400 elsewhere); whole starts at sides 32 and 64
  heat      nominal 0.96: side 48 at 5 and 9 rows, side 24 at 3; nominal 1.04: side 48 at 9 and 15, side 24 at 5 and 9
  run on    11.312's final states, fresh noise (old seed + 100): side 96 from 73 rows, side 48 from 33 and 41,
            2,400 learning times more; side 24 from 17, 4,800 more
  control   a stored run of 11.304, to be given back number for number
A job line: NAME then form_hebb2.py's arguments without the output file; @P@ the parents' folder, @O@ the output
folder, @H@ 11.304's parents. The runner is 11.312's run_list_planted.sh, unchanged."""
import hashlib
import importlib.util
import os
import shutil
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("make_planted", os.path.join(HERE, "..", "d1312_planted", "make_planted.py"))
mp = importlib.util.module_from_spec(_s)
_s.loader.exec_module(mp)
T0, K, ETA, DT, BASE, SETTLE = mp.T, mp.K, mp.ETA, mp.DT, mp.BASE, mp.SETTLE
SEEDS = (83, 84)
SIZE = ((32, (2, 4), 4 * BASE), (64, (6, 10), 6 * BASE))          # side, free rows of sites m, steps
WHOLE = ((32, 4 * BASE), (64, 4 * BASE))
HEAT = ((48, 0.96, (2, 4)), (48, 1.04, (4, 7)), (24, 0.96, (1,)), (24, 1.04, (2, 4)))
RUNON = ((96, 73, 4 * BASE), (48, 33, 4 * BASE), (48, 41, 4 * BASE), (24, 17, 8 * BASE))
OLD_SEEDS = (81, 82)
X_LOW, X_HIGH, EXCESS = 1.2539, 1.2580, 2.65     # the threshold's window and the graded edges, from 11.313's stops


def temp(f):
    return round(f * T0, 6)


def predicted(L, f):
    """Threshold rule: a band widens while its far body stands below x*, x* in (X_LOW, X_HIGH]. Returns the odd
    widths the two ends of the window give (smallest odd width at or above the rows where the body reaches x*)."""
    out = []
    for x in (X_LOW, X_HIGH):
        rows = (1.0 - (K / (temp(f) * x)) ** 2) * 2 * L - EXCESS
        n = int(np.ceil(rows))
        out.append((rows, n if n % 2 == 1 else n + 1))
    return out


def units():
    out = []
    for L, ms, steps in SIZE:
        for m in ms:
            for s in SEEDS:
                n = f"P_L{L}_w{2 * m + 1:02d}_s{s}"
                out.append((steps * L * L, [
                    f"settle_{n} static file:@P@/band_L{L}_m{m}.npz {L} {T0} {ETA} {K} {DT} {SETTLE} {s + 1000}",
                    f"{n} hebbfloor file:@O@/settle_{n}.npz {L} {T0} {ETA} {K} {DT} {steps} {s}"]))
    for L, f, ms in HEAT:
        for m in ms:
            for s in SEEDS:
                n = f"Q_L{L}_f{int(round(f * 100)):03d}_w{2 * m + 1:02d}_s{s}"
                out.append((4 * BASE * L * L, [
                    f"settle_{n} static file:@P@/band_L{L}_m{m}.npz {L} {temp(f)} {ETA} {K} {DT} {SETTLE} {s + 1000}",
                    f"{n} hebbfloor file:@O@/settle_{n}.npz {L} {temp(f)} {ETA} {K} {DT} {4 * BASE} {s}"]))
    for L, steps in WHOLE:
        for s in SEEDS:
            out.append((steps * L * L, [f"W_L{L}_s{s} hebbfloor ordered {L} {T0} {ETA} {K} {DT} {steps} {s}"]))
    for L, w, steps in RUNON:
        for s in OLD_SEEDS:
            out.append((steps * L * L, [f"N_L{L}_w{w}_s{s} hebbfloor file:@P@/cont_P_L{L}_w{w}_s{s}.npz {L} {T0} {ETA} {K} {DT} {steps} {s + 100}"]))
    out.append((BASE * 576, [f"C_stored_coolfloor_p32_f1.00_s71 hebbfloor file:@H@/gathered_s32.npz 24 {T0} {ETA} {K} {DT} {BASE} 71"]))
    return out


def main():
    mode = sys.argv[1]
    if mode == "pred":
        for L, f in ((32, 1.0), (64, 1.0), (48, 0.96), (24, 0.96), (48, 1.04), (24, 1.04), (24, 1.0), (48, 1.0), (96, 1.0)):
            (r1, n1), (r2, n2) = predicted(L, f)
            print(f"side {L} at nominal {f:.2f}: rows where the body reaches the window's ends {r1:.2f}, {r2:.2f}; odd widths {n1}, {n2}")
        return
    d = sys.argv[2]
    os.makedirs(d, exist_ok=True)
    us = units()
    if mode == "parents":
        prev = sys.argv[3]
        need = sorted({(L, m) for L, ms, _ in SIZE for m in ms} | {(L, m) for L, _, ms in HEAT for m in ms})
        for L, m in need:
            th, Kx, Ky = mp.band(L, m)
            assert abs((Kx * Kx).sum() + (Ky * Ky).sum() - 2.0 * L * L * K * K) < 1e-6 * L * L
            np.savez_compressed(os.path.join(d, f"band_L{L}_m{m}.npz"), th=th, Kx=Kx, Ky=Ky)
        with open(os.path.join(d, "cont_sha256.txt"), "w") as fh:
            for L, w, _ in RUNON:
                for s in OLD_SEEDS:
                    src = os.path.join(prev, f"P_L{L}_w{w}_s{s}.npz")
                    shutil.copyfile(src, os.path.join(d, f"cont_P_L{L}_w{w}_s{s}.npz"))
                    fh.write(f"{hashlib.sha256(open(src, 'rb').read()).hexdigest()}  P_L{L}_w{w}_s{s}.npz\n")
        print(f"{len(need)} planted parents written, {len(RUNON) * len(OLD_SEEDS)} final states of 11.312 copied")
        return
    lists, load = [[] for _ in range(7)], [0.0] * 7
    for work, lines in sorted(us, key=lambda u: -u[0]):          # most work first, each to the lightest list
        k = load.index(min(load))
        lists[k] += lines
        load[k] += work
    for k in range(7):
        with open(os.path.join(d, f"jobs_{k + 1}.txt"), "w") as fh:
            fh.write("\n".join(lists[k]) + "\n")
    unit = 4 * BASE * 96 * 96.0
    print(f"{len(us)} runs, {sum(len(u[1]) for u in us)} jobs in 7 lists; work in units of one side-96 run of 2,400 learning times: "
          + ", ".join(f"{v / unit:.2f}" for v in load))


if __name__ == "__main__":
    main()
