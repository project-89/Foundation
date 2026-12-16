"""Post-primary continuation, preserving the exact prefix and all starts."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.special import i0, i1

from centered_contact import alignments, lp100, require
from living_side_rotor import DOC, ROOT, digest, encode, git, graded, manifest, read, save
from rotor_panel import PIDS, permitted_cases, read_backbone, tables
from side_rotor import NGRID, STEPS, STRAIGHT, TOL, Tables

CAP = 2048
PRIMARY = DOC/"predictions.json"


def equilibrium(c, scale):
    """Limit of the scalar update on positive-weight edges at fixed geometry."""
    k = np.zeros_like(c)
    active = (c*6 > 4) & (scale > 0)
    h = c[active]
    lo, hi = np.zeros_like(h), np.full_like(h, 3.)
    for _ in range(56):
        p = (lo+hi)/2
        up = h*i1(p)/i0(p) > p/3
        lo, hi = np.where(up, p, lo), np.where(up, hi, p)
    k[active] = (lo+hi)/2
    require(np.max(abs(c*i1(k)/i0(k)-k/3)) < 1e-12, "limit residual")
    return k


def margin(t, x, k, target):
    """Worst possible move gap if every log I0 stays between its endpoints."""
    l, r, e = t.left, t.right, t.index
    current = t.c[e, x[l], x[r]]
    a, b = np.log(i0(k)), np.log(i0(target))
    gap = t.unary[:, :NGRID]-t.unary[t.nodes, x][:, None]
    old = t.pair[e, x[l], x[r]]
    # Only one vertex turns. Bound every signed gain independently.
    for owner, options, clash in (
            (l, t.c[e, :NGRID, x[r]], t.pair[e, :NGRID, x[r]]),
            (r, t.c[e, x[l], :NGRID], t.pair[e, x[l], :NGRID])):
        delta = t.scale[:, None]*(options-current[:, None])
        upper = np.maximum(delta*a[:, None], delta*b[:, None]).sum(axis=(2, 3))
        np.add.at(gap, owner, clash-old[:, None]-upper)
    gap[t.nodes, x] = np.inf
    return float(np.min(gap[t.active]))


def continue_one(t, trial, fixed):
    x = np.full(t.n, trial["start"])
    k = np.where(t.scale > 0, t.high, 0.)
    def cost(c, k):
        return float((t.scale*(k*k/6-c*np.log(i0(k)))).sum())
    trace, moves = [], []
    clash, c = t.values(x)
    trace.append(clash+cost(c, k))
    stop, gap = False, None
    for n in range(1, CAP+1):
        order = t.active if n % 2 else t.active[::-1]
        moves.append(0 if fixed else t.turn(x, k, order))
        clash, c = t.values(x)
        trace.append(clash+cost(c, k))
        k = k+(c*i1(k)/i0(k)-k/3)
        trace.append(clash+cost(c, k))
        if n < STEPS:
            continue
        if n == STEPS:
            require(trace == trial["trace"] and moves == trial["moves"] and
                    x[t.active].tolist() == trial["phase"], "primary prefix")
        if n == STEPS or moves[-1] == 0 or n == CAP:
            target = equilibrium(c, t.scale)
            gap = None if fixed else margin(t, x, k, target)
            if fixed or gap >= -TOL/2:
                if not fixed:
                    require(t.turn(x.copy(), target, t.active) == 0, "limit turn")
                stop = True
                k = target
                trace.append(clash+cost(c, k))
                break
    require(max(np.diff(trace)) < 1e-8, "continuation descent")
    return dict(start=trial["start"], phase=x[t.active].tolist(), trace=trace, moves=moves,
                clash=clash, hp=cost(c, k), max_drift=float(np.max(abs(c*i1(k)/i0(k)-k/3))),
                margin=gap, settled=stop, sweeps=n)


def extend(table, group):
    for mode in ("permanent", "repulsion"):
        require(all(t["moves"][-1] == 0 for t in group[mode]["trials"]), "control still moving")
    for mode in ("living", "straight_live"):
        trials = [continue_one(table, t, mode == "straight_live") for t in group[mode]["trials"]]
        chosen = min(range(len(trials)), key=lambda j: (trials[j]["trace"][-1], j))
        group[mode] = dict(trials=trials, selected=chosen)


def sources():
    require(digest(PRIMARY.read_bytes()) ==
            "081f96e5d607a9e766bdc04a4bbcfe566427076757d66e9528866a98049dce27", "primary hash")
    extra = [PRIMARY, DOC/"tail.md", ROOT/"Tools"/"RotorLimit.lean",
             ROOT/"Tools"/"RotorMargin.lean", ROOT/"Tools"/"rotor_tail.py"]
    return {**manifest(), **{str(f.relative_to(ROOT)): digest(f.read_bytes()) for f in extra}}


def run(folder):
    require(not git("status", "--porcelain", "--untracked-files=all"), "clean continuation lock")
    inputs, commit = sources(), git("rev-parse", "HEAD")
    raw = read(PRIMARY)
    raw["continuation"] = dict(inputs=inputs, commit=commit, pre_run_bundle_sha256=digest(encode(inputs)))
    source = {p: read_backbone(p) for p in PIDS}
    with TemporaryDirectory(prefix="cone-limit-") as tmp:
        folder_c = Path(tmp)
        require(lp100.compile_benchmark(folder_c) == raw["kernel"], "kernel")
        lp100.init_worker(folder_c)
        def extend_ideal(p, angles, record):
            aa = source[p][0]
            xyz = alignments(aa, angles)[0]
            extend(Tables(aa, xyz[:, :4], xyz[:, 5], lp100.k_hi), record["relax"])
        for n, ((pid, angles), row) in enumerate(zip(permitted_cases(), raw["candidates"], strict=True), 1):
            require(row["torsion_sha256"] == digest(angles.tobytes()), "endpoint identity")
            extend_ideal(pid, angles, row)
            if n % 24 == 0:
                print(n, flush=True)
        for pid, (aa, _, bb, angles) in source.items():
            extend_ideal(pid, angles, raw["projected"][pid])
            extend(tables(aa, bb), raw["observed"][pid])
    folder.mkdir(parents=True, exist_ok=False)
    path = folder/"predictions.json"
    save(path, raw)
    save(folder/"scores.json", graded(path))
    require(git("rev-parse", "HEAD") == commit and not git("status", "--porcelain"), "source changed")
    verify(folder)


def verify(folder):
    raw = read(folder/"predictions.json")
    lock = raw["continuation"]
    require(sources() == lock["inputs"] and digest(encode(sources())) == lock["pre_run_bundle_sha256"],
            "continuation sources")
    scores = read(folder/"scores.json")
    require(graded(folder/"predictions.json") == scores, "score replay")
    groups = [x["relax"] for x in raw["candidates"]+list(raw["projected"].values())]
    groups.extend(raw["observed"].values())
    trials = [r for g in groups for r in g["living"]["trials"]]
    print("settled", sum(t["settled"] for t in trials), "of", len(trials))
    print("max sweeps", max(t["sweeps"] for t in trials))
    print(scores["summary"]["gates"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.out:
        run(args.out)
    else:
        verify(args.verify)
