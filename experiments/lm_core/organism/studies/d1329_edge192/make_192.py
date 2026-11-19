"""11.329: THE LOWER STOP OF A PLANTED BAND AT SIDE 192, a development look with the fast kernel, one run of the
Python instrument beside it. Written BEFORE any run. usage: make_192.py lists DIR | parents DIR | pred
The lattice, its rule, its numbers and the planted band are 11.312's (make_planted.band, unchanged, imported from
its own folder): K 1.5, eta 0.01, dt 0.02, floor arm, nominal 1.00 (T 1.3702). Side 192 has never been run.
Cells: planted at 77 rows of bonds (m = 38) and at 85 rows (m = 42); 4,800 learning times (24,000,000 steps).
Kernel streams 301 and 302 in each cell (names K_...); one Python stream, 401, planted at 85 rows (Y_...).
Why this side: at nominal 1.00 the stops seen so far (9, 13, 21, 29, 45 rows at sides 24, 32, 48, 64, 96) fit both
the threshold rule of 11.313's addendum (make_predict.predicted) and the shorthand rows = side/2 - 3. Side 192 is
the smallest side at which the two part: the rule gives 89 or 91 rows, the shorthand 93."""
import importlib.util, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def _load(name, rel):
    s = importlib.util.spec_from_file_location(name, os.path.join(HERE, "..", rel))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
mp = _load("make_planted", os.path.join("d1312_planted", "make_planted.py"))
T, K, ETA, DT, BASE, SETTLE = mp.T, mp.K, mp.ETA, mp.DT, mp.BASE, mp.SETTLE
L, MS, LENGTH = 192, (38, 42), 8 * BASE
KERNEL_STREAMS, PY_STREAM, PY_M = (301, 302), 401, 42
def lists():
    out = {}
    k = 0
    for m in MS:
        for s in KERNEL_STREAMS:
            k += 1
            n = f"K_L{L}_w{2 * m + 1:02d}_s{s}"
            out[f"jobs_K_{k}.txt"] = [f"settle_{n} static file:@P@/band_L{L}_m{m}.npz {L} {T} {ETA} {K} {DT} {SETTLE} {s + 1000}",
                                      f"{n} hebbfloor file:@O@/settle_{n}.npz {L} {T} {ETA} {K} {DT} {LENGTH} {s}"]
    n = f"Y_L{L}_w{2 * PY_M + 1:02d}_s{PY_STREAM}"
    out["jobs_Y_1.txt"] = [f"settle_{n} static file:@P@/band_L{L}_m{PY_M}.npz {L} {T} {ETA} {K} {DT} {SETTLE} {PY_STREAM + 1000}",
                           f"{n} hebbfloor file:@O@/settle_{n}.npz {L} {T} {ETA} {K} {DT} {LENGTH} {PY_STREAM}"]
    return out
def main():
    mode = sys.argv[1]
    if mode == "pred":
        pe = _load("make_predict", os.path.join("d1314_edge_predict", "make_predict.py"))
        for side in (24, 32, 48, 64, 96, 128, 192, 256):
            lo, hi = pe.predicted(side, 1.0)
            print(f"side {side}: threshold rule {lo[1]} or {hi[1]} rows (the body reaches the window's ends at {lo[0]:.2f} and {hi[0]:.2f}); side/2 - 3 = {side // 2 - 3}")
        return
    d = sys.argv[2]
    os.makedirs(d, exist_ok=True)
    if mode == "parents":
        for m in MS:
            th, Kx, Ky = mp.band(L, m)
            np.savez_compressed(os.path.join(d, f"band_L{L}_m{m}.npz"), th=th, Kx=Kx, Ky=Ky)
        print("parents written"); return
    for name, lines in lists().items():
        open(os.path.join(d, name), "w").write("\n".join(lines) + "\n")
    print(f"{len(lists())} lists written")
if __name__ == "__main__":
    main()
