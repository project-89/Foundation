"""11.304: the Hebbian budget lattice at other sizes, for longer, on fresh seeds and from other starts. Judge once.
usage: judge_sizes.py PRED_SIZES.json RUNS_11304
A bond is WEAK when its coupling is below half the budget's coupling. A cell (kind of run, fraction of T_KT) is
WHOLE when every seed ends with at most 0.01 of its bonds weak (last record and last-quarter mean), NOT WHOLE when
every seed ends with more than 0.01 weak (last record), MIXED otherwise. A mixed cell fails a line that names it.
Lines (a development look; they are there so that hits and misses can be counted):
  S-C0     every planned run has an output.
  S-C3     in every hebb and hebbfloor run sum K^2 stays within 1e-9 of its starting value at every record.
  S-SIZE   ordered start, base length: whole at 0.92, 1.00 and 1.04 for sides 16, 24, 32 and 48; whole at 1.00 and
           1.04 for side 64.
  S-TWIN   at 1.00, for each side, the mean stiffness / T of the learning lattices is within the larger of 0.05 and
           5% of the fixed twin's.
  S-ABOVE  ordered start, base length: not whole at 1.12 for sides 16, 24, 32 and 48.
  S-LONG   side 24 at eight times the base length and side 48 at four times: whole at 1.00 and 1.04.
  S-BAND   the gathered lattice of 11.302 whose weak bonds wrap the torus (K 1.5 at 1.20, seed 32: its body is a
           band), set to another temperature, floor arm (couplings clipped at zero, so that a coupling cannot come
           back with the other sign): not whole at 1.20, 1.08, 1.04 and 1.00; whole at 0.60.
  S-HOLES  the gathered lattice of 11.302 whose body wraps both ways, so that its weak bonds are closed holes
           (seed 31), floor arm: not whole at 1.20; whole at 0.92, 0.84, 0.74 and 0.60.
  S-RAND   random start: whole at 0.74 for sides 24 and 48.
Reported, no line: 1.08 at every size and length, the random starts at 0.92, 1.00 and 1.04, the band parent at
0.74, 0.84 and 0.92, the holes parent at 1.00, 1.04 and 1.08, both parents in the arm without a floor, and for every learning
cell two numbers from the final couplings that do not depend on signs: the share of bonds with |K| below half the
budget's coupling, and the share of plaquettes with an odd number of negative bonds (a lattice with no such
plaquette is a ferromagnet in other coordinates, whatever its signs); every spread, the r read against 2 K / u, the time of the first weak bond, the stiffness along
each direction, and for runs that are not whole the body (share of strong bonds, their mean coupling, the
temperature as a fraction of the body's own edge)."""
import json
import os
import sys

import numpy as np

LINES = ("S-C0", "S-C3", "S-SIZE", "S-TWIN", "S-ABOVE", "S-LONG", "S-BAND", "S-HOLES", "S-RAND")
ASKED = {  # line: ((cells, whole at, not whole at), ...); several cells in one tuple are pooled into one cell
    "S-SIZE": tuple(((c,), (0.92, 1.00, 1.04), ()) for c in ("L16", "L24", "L32", "L48")) + ((("L64",), (1.00, 1.04), ()),),
    "S-ABOVE": tuple(((c,), (), (1.12,)) for c in ("L16", "L24", "L32", "L48")),
    "S-LONG": ((("L24_long8",), (1.00, 1.04), ()), (("L48_long4",), (1.00, 1.04), ())),
    "S-BAND": ((("L24_coolfloor_p32",), (0.60,), (1.20, 1.08, 1.04, 1.00)),),
    "S-HOLES": ((("L24_coolfloor_p31",), (0.92, 0.84, 0.74, 0.60), (1.20,)),),
    "S-RAND": ((("L24_rand",), (0.74,), ()), (("L48_rand",), (0.74,), ())),
}
TWIN = {"L16": "L16_static", "L24": "L24_static", "L32": "L32_static", "L48": "L48_static", "L64": "L64_static"}


def status(ds):
    last = [d["records"][-1]["weak_frac"] for d in ds]
    lastq = [d["last_quarter"]["weak_frac"] for d in ds]
    if all(a <= 0.01 and q <= 0.01 for a, q in zip(last, lastq)):
        return "whole"
    if all(a > 0.01 for a in last):
        return "not whole"
    return "mixed"


def first_weak(d):
    for r in d["records"]:
        if r["weak_frac"] > 0:
            return r["step"] * d["dt"]
    return None


def body(path, k0):
    z = np.load(path)
    allk = np.concatenate([z["Kx"].ravel(), z["Ky"].ravel()])
    strong = allk[allk >= 0.5 * k0]
    return (float(len(strong) / len(allk)), float(strong.mean()) if len(strong) else float("nan"))


def unsigned(path, k0):
    z = np.load(path)
    Kx, Ky = z["Kx"], z["Ky"]
    absweak = float((np.sum(np.abs(Kx) < 0.5 * k0) + np.sum(np.abs(Ky) < 0.5 * k0)) / (2 * Kx.size))
    sx, sy = np.where(Kx < 0, -1.0, 1.0), np.where(Ky < 0, -1.0, 1.0)
    frus = float(np.mean(sx * np.roll(sy, -1, 1) * np.roll(sx, -1, 0) * sy < 0))
    return absweak, frus


def main():
    pj, out = json.load(open(sys.argv[1])), sys.argv[2]
    fails, counts = {k: [] for k in LINES}, {k: 0 for k in LINES}
    data, rows = {}, {}
    for row in pj["rows"]:
        rows[(row["cell"], row["fraction"])] = row
        for seed in row["seeds"]:
            name = f"S_{row['cell']}_f{row['fraction']:.2f}_s{seed}"
            counts["S-C0"] += 1
            p = os.path.join(out, name + ".json")
            if not os.path.exists(p):
                fails["S-C0"].append(name)
                continue
            d = json.load(open(p))
            d["_npz"] = p.replace(".json", ".npz")
            data.setdefault((row["cell"], row["fraction"]), []).append(d)
            if row["arm"] in ("hebb", "hebbfloor"):
                counts["S-C3"] += 1
                if max(abs(r["budget_ratio"] - 1.0) for r in d["records"]) > 1e-9:
                    fails["S-C3"].append(name)
    mean_y = {}
    print(f"{'cell':13s} {'frac':>5s} {'g':>5s} {'weak at the end, by seed':>28s} {'neg':>6s} {'spread':>7s} {'align':>6s} {'Y/T':>6s} {'Yx/T':>6s} {'Yy/T':>6s} "
          f"{'r read':>7s} {'2K/u':>6s} {'first weak t':>26s} {'|K| weak':>8s} {'frustr':>6s}  status")
    for (c, f), row in sorted(rows.items()):
        ds = data.get((c, f), [])
        if len(ds) != len(row["seeds"]):
            continue
        learns = row["arm"] in ("hebb", "hebbfloor")
        st = status(ds) if learns else "fixed twin"
        h = [d["half"] for d in ds]
        mean_y[(c, f)] = float(np.mean([x["upsilon_over_T"] for x in h]))
        rr = [x.get("r_read") for x in h]
        fw = [first_weak(d) for d in ds]
        T = row["T"]
        line = (f"{c:13s} {f:5.2f} {row['g']:5.2f} " + ",".join(f"{d['records'][-1]['weak_frac']:.3f}" for d in ds).rjust(28)
                + f" {np.mean([d['records'][-1]['neg_frac'] for d in ds]):6.3f} {np.mean([x['spread_all'] for x in h]):7.4f} "
                + f"{np.mean([x['cos'] for x in h]):6.3f} {mean_y[(c, f)]:6.3f} {np.mean([x['upsilon_x'] for x in h]) / T:6.3f} "
                + f"{np.mean([x['upsilon_y'] for x in h]) / T:6.3f} " + (f"{np.mean(rr):7.3f}" if all(rr) else "      -")
                + f" {row['r_pencil']:6.3f} " + ",".join("-" if t is None else f"{t:.0f}" for t in fw).rjust(26))
        if learns:
            un = [unsigned(d["_npz"], d["kinit"]) for d in ds]
            line += f" {np.mean([a for a, _ in un]):8.3f} {np.mean([b for _, b in un]):6.3f}"
        else:
            line += "        -      -"
        line += f"  {st}"
        if learns and st != "whole":
            bs = [body(d["_npz"], d["kinit"]) for d in ds if d["records"][-1]["weak_frac"] > 0.01]
            share, kb_ = float(np.mean([b[0] for b in bs])), float(np.nanmean([b[1] for b in bs]))
            line += f"   body (runs not whole): share {share:.3f}, coupling {kb_:.3f}, at {f * row['K'] / kb_:.3f} of its own edge"
        print(line)

    def pooled(cells, f):
        ds = []
        for c in cells:
            if len(data.get((c, f), [])) != len(rows[(c, f)]["seeds"]):
                return "missing"
            ds += data[(c, f)]
        return status(ds)

    for line, groups in ASKED.items():
        for cells, whole_at, not_at in groups:
            for f, want in [(x, "whole") for x in whole_at] + [(x, "not whole") for x in not_at]:
                counts[line] += 1
                got = pooled(cells, f)
                if got != want:
                    fails[line].append(f"{'+'.join(cells)} f{f:.2f} is {got}, asked {want}")
    for c, tw in TWIN.items():
        counts["S-TWIN"] += 1
        yb, ys = mean_y.get((c, 1.00)), mean_y.get((tw, 1.00))
        if yb is None or ys is None or abs(yb - ys) > max(0.05, 0.05 * abs(ys)):
            fails["S-TWIN"].append(f"{c} stiffness / T at 1.00: learning {yb}, fixed twin {ys}")
    print("\nLINES")
    for k in LINES:
        n, fl = counts[k], fails[k]
        word = "NO CASES" if n == 0 else ("HOLDS" if not fl else "FAILS")
        print(f"  {k:8s} {word}  ({n - len(fl)} of {n})" + (("  failing: " + "; ".join(fl)) if fl else ""))


if __name__ == "__main__":
    main()
