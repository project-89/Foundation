"""11.312: flat bands of chosen width planted in the Hebbian budget lattice (floor arm) at the fixed lattice's edge.
The cells, the planted parents and the job lists, written BEFORE any run of this study.
usage: make_planted.py lists DIR [toy]     writes jobs_1.txt .. jobs_8.txt into DIR
       make_planted.py parents DIR [toy]   writes the planted parents band_L{L}_m{m}.npz into DIR
The lattice, its rule and its numbers are 11.304's (form_hebb2.py, unchanged): K 1.5, eta 0.01, dt 0.02, T 1.3702
(nominal fraction 1.00: the edge of the time-stepped fixed lattice of side 24). Arm hebbfloor: couplings clipped at 0.
A planted band: m free rows of sites, that is m rows of bonds along the band and m + 1 across it at zero (2m + 1
rows of bonds), and every other bond at K / sqrt(1 - w), w the band's share of the bonds, so that the total sum K^2
is the whole lattice's. Phases: the body ordered, the free rows random. Each planted run is two jobs in a row: the
phases are settled on the fixed planted lattice first (arm static, 6,000 time units), then the rule is turned on.
A job line: NAME then form_hebb2.py's arguments without the output file; @P@ the parents' folder, @O@ the output
folder, @H@ 11.304's parents (studies/d1304_hebb_sizes/parents)."""
import os
import sys

import numpy as np

T, K, ETA, DT, BASE, SETTLE = 1.3702, 1.5, 0.01, 0.02, 3000000, 300000
LENGTH = 4 * BASE                                   # 2,400 learning times
# (side, free rows of sites m of each planted band): 5, 9, 17 rows of bonds; 3, 9, 15, 23, 33, 41; 25, 49, 73
PLANTED = ((24, (2, 4, 8)), (48, (1, 4, 7, 11, 16, 20)), (96, (12, 24, 36)))
WHOLE = (48, 96)
SEEDS = (81, 82)
TOY = dict(planted=((8, (1, 2)), (12, (1, 2, 3)), (16, (2, 4))), whole=(12, 16), length=40000, settle=4000, base=20000)


def band(L, m):
    """The planted lattice: th, Kx, Ky. Kx[i, j] joins (i, j) and (i, j + 1); Ky[i, j] joins (i, j) and (i + 1, j).
    Free rows of sites are rows 0 .. m - 1."""
    w = (2 * m + 1) / (2.0 * L)
    kb = K / np.sqrt(1.0 - w)
    Kx, Ky = np.full((L, L), kb), np.full((L, L), kb)
    Kx[0:m, :] = 0.0
    Ky[0:m, :] = 0.0
    Ky[L - 1, :] = 0.0
    rng = np.random.default_rng(1312000 + 100 * L + m)
    th = 0.01 * rng.standard_normal((L, L))
    th[0:m, :] = rng.uniform(0.0, 2.0 * np.pi, (m, L))
    return th, Kx, Ky


def units(toy):
    planted, whole = (TOY["planted"], TOY["whole"]) if toy else (PLANTED, WHOLE)
    length, settle, base = (TOY["length"], TOY["settle"], TOY["base"]) if toy else (LENGTH, SETTLE, BASE)
    out = []
    for L, ms in planted:
        for m in ms:
            for s in SEEDS:
                name = f"P_L{L}_w{2 * m + 1:02d}_s{s}"
                out.append((length * L * L, [
                    f"settle_{name} static file:@P@/band_L{L}_m{m}.npz {L} {T} {ETA} {K} {DT} {settle} {s + 1000}",
                    f"{name} hebbfloor file:@O@/settle_{name}.npz {L} {T} {ETA} {K} {DT} {length} {s}"]))
    for L in whole:
        for s in SEEDS:
            out.append((length * L * L, [f"W_L{L}_s{s} hebbfloor ordered {L} {T} {ETA} {K} {DT} {length} {s}"]))
    if not toy:   # the instrument's own control: a stored run of 11.304, to be given back number for number
        out.append((base * 576, [f"C_stored_coolfloor_p32_f1.00_s71 hebbfloor file:@H@/gathered_s32.npz 24 {T} {ETA} {K} {DT} {base} 71"]))
    return out, planted


def main():
    mode, d = sys.argv[1], sys.argv[2]
    toy = len(sys.argv) > 3 and sys.argv[3] == "toy"
    us, planted = units(toy)
    os.makedirs(d, exist_ok=True)
    if mode == "parents":
        for L, ms in planted:
            for m in ms:
                th, Kx, Ky = band(L, m)
                assert abs((Kx * Kx).sum() + (Ky * Ky).sum() - 2.0 * L * L * K * K) < 1e-6 * L * L
                np.savez_compressed(os.path.join(d, f"band_L{L}_m{m}.npz"), th=th, Kx=Kx, Ky=Ky)
        print(f"{sum(len(ms) for _, ms in planted)} planted parents written")
        return
    lists, load = [[] for _ in range(8)], [0.0] * 8
    for work, lines in sorted(us, key=lambda u: -u[0]):          # most work first, each to the lightest list
        k = load.index(min(load))
        lists[k] += lines
        load[k] += work
    for k in range(8):
        with open(os.path.join(d, f"jobs_{k + 1}.txt"), "w") as fh:
            fh.write("\n".join(lists[k]) + "\n")
    base = (TOY["base"] if toy else BASE) * 576.0
    print(f"{len(us)} runs in 8 lists; work in units of one side-24 base run: " + ", ".join(f"{v / base:.0f}" for v in load))


if __name__ == "__main__":
    main()
