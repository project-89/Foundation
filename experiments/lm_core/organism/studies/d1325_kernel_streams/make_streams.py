"""11.325: eight fresh streams from each instrument (the Python form_hebb2.py and the Rust kernel) in the two cells
where 11.324's qualification missed. Written BEFORE any run. usage: make_streams.py lists DIR | parents DIR
Cells (11.312's planted band, unchanged; nominal 1.00; 2,400 learning times): side 48 planted at 15 rows, side 24
planted at 9 rows. Python streams 101 to 108 (names Y_...), kernel streams 201 to 208 (names K_...). Lists
jobs_K_1..8 (kernel) and jobs_Y_1..8 (Python): one side-48 and one side-24 run each."""
import importlib.util, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("make_planted", os.path.join(HERE, "..", "d1312_planted", "make_planted.py"))
mp = importlib.util.module_from_spec(_s); _s.loader.exec_module(mp)
T, K, ETA, DT, LENGTH, SETTLE = mp.T, mp.K, mp.ETA, mp.DT, mp.LENGTH, mp.SETTLE
CELLS = ((48, 7), (24, 4))
def main():
    mode, d = sys.argv[1], sys.argv[2]
    os.makedirs(d, exist_ok=True)
    if mode == "parents":
        for L, m in CELLS:
            th, Kx, Ky = mp.band(L, m)
            np.savez_compressed(os.path.join(d, f"band_L{L}_m{m}.npz"), th=th, Kx=Kx, Ky=Ky)
        print("parents written"); return
    for arm, base in (("K", 200), ("Y", 100)):
        for k in range(1, 9):
            lines = []
            for L, m in CELLS:
                n = f"{arm}_L{L}_w{2 * m + 1:02d}_s{base + k}"
                lines += [f"settle_{n} static file:@P@/band_L{L}_m{m}.npz {L} {T} {ETA} {K} {DT} {SETTLE} {base + k + 1000}",
                          f"{n} hebbfloor file:@O@/settle_{n}.npz {L} {T} {ETA} {K} {DT} {LENGTH} {base + k}"]
            open(os.path.join(d, f"jobs_{arm}_{k}.txt"), "w").write("\n".join(lines) + "\n")
    print("16 lists written")
if __name__ == "__main__":
    main()
