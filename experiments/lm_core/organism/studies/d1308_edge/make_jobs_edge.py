"""11.308: writes the job lists of the edge comparison (fixed lattices only). usage: make_jobs_edge.py RUNS1304
RUNS1304 is the folder of 11.304's stored runs (their final couplings are used as fixed patterns; nothing is
written there). A job line: NAME then fe_mc.py's arguments without the output file. @RUNS@ stands for RUNS1304.
Lists jobs_1.txt .. jobs_8.txt are filled longest job first, each job to the list with the least work so far."""
import glob
import json
import os
import sys

RUNS = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
G_FULL, G_STRIP, G_FILE = "0.025:2.0:0.025", "0.025:1.9:0.025", "0.025:1.0:0.025"
jobs = []  # (cost, line)


def add(name, args, sites, passes, points):
    jobs.append((sites * passes * points, f"{name} {args}"))


# bulk reference and its finite-size check (exact sampler)
for L, th, me in ((32, 4000, 40000), (64, 4000, 20000), (128, 4000, 20000)):
    add(f"U{L}", f"metro uniform {L} {G_FULL} {th} {me} 1", L * L, th + me, 80)
# the whole lattice and the banded lattices of each box
for L, th, me, seeds in ((24, 3000, 40000, (1, 2)), (48, 3000, 20000, (1,)), (96, 3000, 16000, (1,))):
    ms = list(range(0, L // 2 + 1)) if L < 96 else [0, 1, 2, 3] + list(range(4, 49, 2))
    for sd in seeds:
        add(f"W{L}_s{sd}", f"metro uniform {L} {G_FULL} {th} {me} {sd}", L * L, th + me, 80)
        for m in ms:
            R = L - m
            add(f"B{L}_R{R}_s{sd}", f"metro strip:{R} {L} {G_STRIP} {th} {me} {sd}", R * L, th + me, 76)
# controls: exact chains; the exact sampler at the edge; the time-stepped sampler at three steps and against the twins
add("C24_chains", f"metro chains 24 {G_STRIP} 3000 40000 1", 576, 43000, 76)
add("X24_metro", "metro uniform 24 1.0947307:1.0947307:1 5000 400000 1", 576, 405000, 1)
for dt, me in ((0.02, 2000000), (0.01, 4000000), (0.005, 8000000)):
    add(f"X24_lang_dt{dt}", f"lang uniform 24 1.3702 {dt} 1.5:1.5:1 {int(20 / dt)} {me} 1", 576, me * 0.5, 1)
for L, f, seeds in ((24, 1.00, (1, 2, 3, 4)), (24, 1.08, (1, 2, 3, 4)), (48, 1.00, (1, 2))):
    for sd in seeds:
        add(f"T{L}_f{f:.2f}_s{sd}", f"lang uniform {L} {1.3702 * f:.6f} 0.02 1.5:1.5:1 150000 150000 {sd}",
            L * L, 300000 * 0.5, 1)
# the time-stepped lattice's alignment against its coupling at three temperatures (secondary line)
for f in (0.92, 1.00, 1.08):
    add(f"D64_f{f:.2f}", f"lang uniform 64 {1.3702 * f:.6f} 0.02 0.05:2.6:0.05 20000 200000 1", 4096, 220000 * 0.5, 52)
# stored end states of 11.304 as fixed patterns
cells = ["S_L24_f1.00", "S_L24_f1.08", "S_L24_long8_f1.00", "S_L24_long8_f1.08",
         "S_L24_coolfloor_p31_f0.92", "S_L24_coolfloor_p31_f1.00", "S_L24_coolfloor_p31_f1.04",
         "S_L24_coolfloor_p31_f1.08", "S_L24_coolfloor_p32_f0.92", "S_L24_coolfloor_p32_f1.00",
         "S_L24_coolfloor_p32_f1.04", "S_L24_coolfloor_p32_f1.08",
         "S_L48_f1.00", "S_L48_f1.04", "S_L48_long4_f1.04", "S_L64_f1.00", "S_L64_f1.04"]
n_files = 0
for cell in cells:
    for jf in sorted(glob.glob(os.path.join(RUNS, cell + "_s*.json"))):
        d = json.load(open(jf))
        name = os.path.basename(jf)[:-5]
        L, T = d["L"], d["T"]
        add(f"F_{name}", f"metro file:@RUNS@/{name}.npz@{T!r} {L} {G_FILE} 3000 20000 1", L * L, 23000, 40)
        n_files += 1
jobs.sort(key=lambda t: -t[0])
lists, load = [[] for _ in range(8)], [0.0] * 8
for cost, line in jobs:
    k = load.index(min(load))
    lists[k].append(line)
    load[k] += cost
for k in range(8):
    with open(os.path.join(HERE, f"jobs_{k + 1}.txt"), "w") as fh:
        fh.write("\n".join(lists[k]) + "\n")
est = [round(v * 90e-9 / 60) for v in load]
print(f"{len(jobs)} jobs ({n_files} stored states); minutes per list at 90 ns per site and pass: {est}")
