"""11.303, POST HOC (written after the judge's output was read; nothing here is a line).
usage: posthoc_hebb.py PRED_HEBB.json RUNS_11302 TABLE_DIR
For every learning cell: the weak share over time (first, peak, at a quarter, half, three quarters, end), the
stiffness along x and along y, and from the final couplings: the share of plaquettes with an odd number of negative
bonds (frustrated), the largest connected cluster of sites joined by strong bonds (K >= half the budget's coupling)
as a share of the sites, whether it wraps the torus along x and along y, the mean coupling of strong bonds whose
four neighbouring bonds along the same line and across are all strong (interior), and the fixed lattice's
stiffness / T at that temperature from the table of 11.281."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "d1281_living_diagram"))
import predict  # noqa: E402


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
    cells, _ = predict.load(sys.argv[3])
    tab = predict.Table(cells)
    print(f"{'cell':15s} {'frac':>5s} {'seed':>4s} | weak: {'first t':>8s} {'peak':>6s} {'1/4':>6s} {'1/2':>6s} {'3/4':>6s} {'end':>6s} | "
          f"{'Yx/T':>6s} {'Yy/T':>6s} {'twin Y/T':>8s} | {'frustr':>6s} {'cluster':>7s} {'wraps':>6s} {'n cl':>5s} {'K interior':>10s} {'own edge':>8s}")
    for row in sorted(pj["rows"], key=lambda r: (r["cell"], r["fraction"])):
        if row["arm"] == "static":
            continue
        for seed in pj["seeds"]:
            p = os.path.join(out, f"H_{row['cell']}_f{row['fraction']:.2f}_s{seed}.json")
            d = json.load(open(p))
            z = np.load(p.replace(".json", ".npz"))
            Kx, Ky = z["Kx"], z["Ky"]
            k0, T = d["kinit"], d["T"]
            w = [r["weak_frac"] for r in d["records"]]
            n = len(w)
            first = next((r["step"] * d["dt"] for r in d["records"] if r["weak_frac"] > 0), None)
            sx, sy = np.sign(Kx), np.sign(Ky)
            fr = float(np.mean(sx * np.roll(sy, -1, 1) * np.roll(sx, -1, 0) * sy < 0))
            share, (wx, wy), ncl = clusters(Kx, Ky, 0.5 * k0)
            sX, sY = Kx >= 0.5 * k0, Ky >= 0.5 * k0
            inx = sX & np.roll(sX, 1, 1) & np.roll(sX, -1, 1) & sY & np.roll(sY, 1, 0) & np.roll(sY, -1, 1) & np.roll(np.roll(sY, 1, 0), -1, 1)
            iny = sY & np.roll(sY, 1, 0) & np.roll(sY, -1, 0) & sX & np.roll(sX, 1, 1) & np.roll(sX, -1, 0) & np.roll(np.roll(sX, 1, 1), -1, 0)
            ki = np.concatenate([Kx[inx], Ky[iny]])
            kin = float(ki.mean()) if len(ki) else float("nan")
            h = d["half"]
            twin = float(tab.get("yT", row["K"] / T, row["K"] * d["dt"]))
            print(f"{row['cell']:15s} {row['fraction']:5.2f} {seed:4d} | " + (f"{first:8.0f}" if first is not None else "       -")
                  + f" {max(w):6.3f} {w[n // 4]:6.3f} {w[n // 2]:6.3f} {w[3 * n // 4]:6.3f} {w[-1]:6.3f} | "
                  + f"{h['upsilon_x'] / T:6.3f} {h['upsilon_y'] / T:6.3f} {twin:8.3f} | {fr:6.3f} {share:7.3f} "
                  + f"{'x' if wx else '-'}{'y' if wy else '-'}".rjust(6) + f" {ncl:5d} {kin:10.3f} "
                  + (f"{row['fraction'] * row['K'] / kin:8.3f}" if kin == kin else "       -"))


if __name__ == "__main__":
    main()
