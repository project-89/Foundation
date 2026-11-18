"""11.306, a reading tool PREPARED BEFORE the judge's output was read (written while the runs went; no line).
usage: posthoc_sizes.py PRED_SIZES.json RUNS_11304
For every learning run: the weak share over time (first weak bond, peak, quarter, half, three quarters, end), the
stiffness along x and along y, and from the final couplings, with signs set aside (|K|): the share of bonds with
|K| below half the budget's coupling, the share of plaquettes with an odd number of negative bonds, the largest
cluster of sites joined by strong bonds (|K| >= half the budget's coupling) as a share of the sites and whether it
wraps the torus along x, along y; whether the WEAK bonds' dual cluster wraps (a band of weak bonds: the largest
strong cluster does not wrap both ways); the mean |K| of strong bonds whose neighbouring bonds are all strong
(interior) and the temperature as a fraction of that body's own edge. Rows are grouped by cell; the fixed twins'
stiffness / T at the same side and temperature is printed beside them where this look ran a twin."""
import json, os, sys
import numpy as np


def clusters(Kx, Ky, thr):
    L = Kx.shape[0]
    lab = -np.ones((L, L), dtype=int)
    sizes, wraps = [], []
    for i0 in range(L):
        for j0 in range(L):
            if lab[i0, j0] >= 0:
                continue
            c = len(sizes)
            lab[i0, j0] = c
            pos = {(i0, j0): (0, 0)}
            stack, wx, wy = [(i0, j0)], False, False
            while stack:
                i, j = stack.pop()
                pi, pj = pos[(i, j)]
                for ni, nj, k, di, dj in (((i, (j + 1) % L, Kx[i, j], 0, 1)), ((i, (j - 1) % L, Kx[i, (j - 1) % L], 0, -1)),
                                          (((i + 1) % L, j, Ky[i, j], 1, 0)), (((i - 1) % L, j, Ky[(i - 1) % L, j], -1, 0))):
                    if k < thr:
                        continue
                    if lab[ni, nj] < 0:
                        lab[ni, nj] = c
                        pos[(ni, nj)] = (pi + di, pj + dj)
                        stack.append((ni, nj))
                    elif lab[ni, nj] == c:
                        qi, qj = pos[(ni, nj)]
                        wy = wy or (qi != pi + di)
                        wx = wx or (qj != pj + dj)
            sizes.append(len(pos)); wraps.append((wx, wy))
    b = int(np.argmax(sizes))
    return sizes[b] / (L * L), wraps[b], len(sizes)



def main():
    pj, out = json.load(open(sys.argv[1])), sys.argv[2]
    twin = {}
    for row in pj["rows"]:
        if row["arm"] != "static":
            continue
        ys = []
        for seed in row["seeds"]:
            p = os.path.join(out, f"S_{row['cell']}_f{row['fraction']:.2f}_s{seed}.json")
            if os.path.exists(p):
                ys.append(json.load(open(p))["half"]["upsilon_over_T"])
        if ys:
            twin[(row["L"], row["fraction"])] = float(np.mean(ys))
    print(f"{'cell':18s} {'frac':>5s} {'seed':>4s} | weak: {'first t':>8s} {'peak':>6s} {'1/4':>6s} {'1/2':>6s} {'3/4':>6s} {'end':>6s} | "
          f"{'Yx/T':>6s} {'Yy/T':>6s} {'twin':>6s} | {'|K|weak':>7s} {'frustr':>6s} {'cluster':>7s} {'wraps':>6s} {'shape':>6s} {'K inter':>8s} {'own edge':>8s}")
    for row in sorted(pj["rows"], key=lambda r: (r["cell"], r["fraction"])):
        if row["arm"] == "static":
            continue
        for seed in row["seeds"]:
            p = os.path.join(out, f"S_{row['cell']}_f{row['fraction']:.2f}_s{seed}.json")
            if not os.path.exists(p):
                continue
            d = json.load(open(p))
            z = np.load(p.replace(".json", ".npz"))
            Kx, Ky = np.abs(z["Kx"]), np.abs(z["Ky"])
            k0, T = d["kinit"], d["T"]
            w = [r["weak_frac"] for r in d["records"]]
            n = len(w)
            first = next((r["step"] * d["dt"] for r in d["records"] if r["weak_frac"] > 0), None)
            sx, sy = np.where(z["Kx"] < 0, -1.0, 1.0), np.where(z["Ky"] < 0, -1.0, 1.0)
            fr = float(np.mean(sx * np.roll(sy, -1, 1) * np.roll(sx, -1, 0) * sy < 0))
            absweak = float((np.sum(Kx < 0.5 * k0) + np.sum(Ky < 0.5 * k0)) / (2 * Kx.size))
            share, (wx, wy), ncl = clusters(Kx, Ky, 0.5 * k0)
            shape = "whole" if absweak <= 0.01 else ("holes" if (wx and wy) else ("band" if (wx or wy) else "island"))
            sX, sY = Kx >= 0.5 * k0, Ky >= 0.5 * k0
            inx = sX & np.roll(sX, 1, 1) & np.roll(sX, -1, 1) & sY & np.roll(sY, 1, 0) & np.roll(sY, -1, 1) & np.roll(np.roll(sY, 1, 0), -1, 1)
            iny = sY & np.roll(sY, 1, 0) & np.roll(sY, -1, 0) & sX & np.roll(sX, 1, 1) & np.roll(sX, -1, 0) & np.roll(np.roll(sX, 1, 1), -1, 0)
            ki = np.concatenate([Kx[inx], Ky[iny]])
            kin = float(ki.mean()) if len(ki) else float("nan")
            h = d["half"]
            tw = twin.get((row["L"], row["fraction"]))
            print(f"{row['cell']:18s} {row['fraction']:5.2f} {seed:4d} | " + (f"{first:8.0f}" if first is not None else "       -")
                  + f" {max(w):6.3f} {w[n // 4]:6.3f} {w[n // 2]:6.3f} {w[3 * n // 4]:6.3f} {w[-1]:6.3f} | "
                  + f"{h['upsilon_x'] / T:6.3f} {h['upsilon_y'] / T:6.3f} " + (f"{tw:6.3f}" if tw is not None else "     -")
                  + f" | {absweak:7.3f} {fr:6.3f} {share:7.3f} " + f"{'x' if wx else '-'}{'y' if wy else '-'}".rjust(6)
                  + f" {shape:>6s} {kin:8.3f} " + (f"{row['fraction'] * row['K'] / kin:8.3f}" if kin == kin else "       -"))


if __name__ == "__main__":
    main()
