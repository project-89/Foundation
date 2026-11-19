"""11.319: does the fast kernel (fast_lattice/lattice_kernel.rs) give 11.313's planted-band end states? The cells,
parents and job lists, written BEFORE any run. usage: make_qual.py lists DIR | make_qual.py parents DIR
The planted band is 11.312's (make_planted.band, imported unchanged); the cells are 11.312's at sides 24 and 48 with
the whole start of side 48; two streams of the kernel's own noise (91, 92). A job line: NAME then fast_hebb.py's
arguments without the output file; @P@ the parents' folder, @O@ the output folder."""
import importlib.util
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("make_planted", os.path.join(HERE, "..", "d1312_planted", "make_planted.py"))
mp = importlib.util.module_from_spec(_s)
_s.loader.exec_module(mp)
T, K, ETA, DT, LENGTH, SETTLE = mp.T, mp.K, mp.ETA, mp.DT, mp.LENGTH, mp.SETTLE
CELLS = ((24, (2, 4, 8)), (48, (1, 4, 7, 11, 16, 20)))
SEEDS = (91, 92)


def units():
    out = []
    for L, ms in CELLS:
        for m in ms:
            for s in SEEDS:
                n = f"P_L{L}_w{2 * m + 1:02d}_s{s}"
                out.append((L * L, [f"settle_{n} static file:@P@/band_L{L}_m{m}.npz {L} {T} {ETA} {K} {DT} {SETTLE} {s + 1000}",
                                    f"{n} hebbfloor file:@O@/settle_{n}.npz {L} {T} {ETA} {K} {DT} {LENGTH} {s}"]))
    for s in SEEDS:
        out.append((48 * 48, [f"W_L48_s{s} hebbfloor ordered 48 {T} {ETA} {K} {DT} {LENGTH} {s}"]))
    return out


def main():
    mode, d = sys.argv[1], sys.argv[2]
    os.makedirs(d, exist_ok=True)
    if mode == "parents":
        for L, ms in CELLS:
            for m in ms:
                th, Kx, Ky = mp.band(L, m)
                np.savez_compressed(os.path.join(d, f"band_L{L}_m{m}.npz"), th=th, Kx=Kx, Ky=Ky)
        print("parents written")
        return
    lists, load = [[] for _ in range(8)], [0.0] * 8
    for work, lines in sorted(units(), key=lambda u: -u[0]):
        k = load.index(min(load))
        lists[k] += lines
        load[k] += work
    for k in range(8):
        open(os.path.join(d, f"jobs_{k + 1}.txt"), "w").write("\n".join(lists[k]) + "\n")
    print(f"{len(units())} runs in 8 lists; sites per list: " + ", ".join(f"{int(v)}" for v in load))


if __name__ == "__main__":
    main()
