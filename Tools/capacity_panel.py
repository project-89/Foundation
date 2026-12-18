"""Pure-geometry balanced over-compact / over-extended panel generator.

Uses ONLY measured backbones, proper-fit C-alpha RMSD, C-alpha radius of gyration,
minimum non-local C-alpha distance (>= 3.2 A), and blind steric comfort prepacking
(`return_comfort`). Zero folding score, native contacts, or polar rewards enter
panel generation or matching.
"""
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
from pathlib import Path
import sys

import numpy as np

from bend_model import properties
from check_elastic_results import measured
from capacity_match import N_PAIRS, N_STRATUM, match_target
from contact_panel import PANELS, digest, require
from funnel_ladder import _rmsd
from return_panel import PIN, POOL
from return_worker import comfort, library
from tip_archive import ROOT, checked, pack, save

SEED_BASE = 89410000
SHUFFLE_SEED = 89419999
MIN_CA_DIST = 3.2
BANDS = dict(near=(1.5, 3.5), far=(4.5, 8.0))
RG_GAP = (0.10, 0.50)
# Draw budgets fixed before generation (larger compact far budget for tight 1PGB).
BUDGET = dict(
    near=dict(compact=512, extended=512),
    far=dict(compact=2048, extended=512),
)


def _rg_batch(x):
    ca = x[:, :, 1, :]
    c = ca - ca.mean(axis=1, keepdims=True)
    return np.sqrt((c * c).sum(axis=(1, 2)) / ca.shape[1])


def _min_ca_batch(x, tri_i, tri_j):
    ca = x[:, :, 1, :]
    diff = ca[:, tri_i, :] - ca[:, tri_j, :]
    return np.sqrt((diff * diff).sum(axis=-1)).min(axis=1)


def _rotate_one_torsion_batch(x, pivots, angles):
    """Apply one distinct (pivot, angle) per candidate in a batch of shape (B, n, 4, 3)."""
    out = x.copy()
    B, n = x.shape[0], x.shape[1]
    flat = out.reshape(B, 4 * n, 3)
    for b in range(B):
        p = int(pivots[b])
        theta = float(angles[b])
        i, is_psi = divmod(p, 2)
        if is_psi == 0:
            # phi at residue i: axis CA[i] - N[i], center CA[i], move C[i], O[i], i+1..
            p0, p1 = out[b, i, 0], out[b, i, 1]
            tail = flat[b, 4 * i + 2:]
        else:
            # psi at residue i: axis C[i] - CA[i], center C[i], move O[i], i+1..
            p0, p1 = out[b, i, 1], out[b, i, 2]
            tail = flat[b, 4 * i + 3:]
        axis = p1 - p0
        axis = axis / np.linalg.norm(axis)
        co, si = np.cos(theta), np.sin(theta)
        v = tail - p1
        cross = np.cross(axis, v)
        dot = (v @ axis)[:, None]
        tail[:] = p1 + co * v + si * cross + (1.0 - co) * dot * axis
    out -= out[:, :, 1, :].mean(axis=1, keepdims=True)[:, :, None, :]
    return out


def evolve_stratum(ref, aa, band, stratum, count, seed):
    """Evolve `count` independent geometries targeting (band, stratum) using pure geometry."""
    rng = np.random.Generator(np.random.PCG64(seed))
    n = len(aa)
    r0 = float(_rg_batch(ref[None])[0])
    tri_i, tri_j = np.triu_indices(n, k=3)

    avail = np.ones((n, 2), bool)
    avail[0, 0] = False
    avail[-1, 1] = False
    avail[aa == 12, 0] = False
    valid_pivots = np.flatnonzero(avail.ravel())

    d_center = 2.5 if band == "near" else 5.25
    d_goal = rng.uniform(d_center - 0.6, d_center + 0.6, size=count)
    sign = -1.0 if stratum == "compact" else 1.0
    dr_goal = sign * rng.uniform(0.12, 0.40, size=count)

    # Evolve in deterministic batches of 128 for speed and exact reproducibility.
    x_all = np.empty((count, n, 4, 3), float)
    accepted_counts = np.zeros(count, np.int32)
    rms_turns = np.zeros(count, float)

    batch_size = 128
    for start in range(0, count, batch_size):
        end = min(start + batch_size, count)
        B = end - start
        x = np.broadcast_to(ref[None], (B, n, 4, 3)).copy()
        x -= x[:, :, 1, :].mean(axis=1, keepdims=True)[:, :, None, :]
        dg = d_goal[start:end]
        drg = dr_goal[start:end]
        d_cur = _rmsd(x, ref)
        r_cur = _rg_batch(x)
        loss_cur = ((d_cur - dg) / dg) ** 2 + ((r_cur - r0 - drg) / 0.8) ** 2
        acc_b = np.zeros(B, np.int32)
        cum_turn = np.zeros((B, 2 * n), float)

        for step_idx in range(140):
            stage1 = step_idx < 95
            bound = np.deg2rad(38.0 if stage1 else 12.0)
            slack = 0.025 if stage1 else 0.0
            piv = rng.choice(valid_pivots, size=B)
            ang = rng.uniform(-bound, bound, size=B)
            cand = _rotate_one_torsion_batch(x, piv, ang)
            mca = _min_ca_batch(cand, tri_i, tri_j)
            d_new = _rmsd(cand, ref)
            r_new = _rg_batch(cand)
            loss_new = ((d_new - dg) / dg) ** 2 + ((r_new - r0 - drg) / 0.8) ** 2
            take = (mca >= MIN_CA_DIST) & (loss_new < loss_cur + slack)
            if np.any(take):
                x[take] = cand[take]
                loss_cur[take] = loss_new[take]
                acc_b[take] += 1
                idx_take = np.flatnonzero(take)
                cum_turn[idx_take, piv[idx_take]] += ang[idx_take]

        x_all[start:end] = x
        accepted_counts[start:end] = acc_b
        rms_turns[start:end] = np.sqrt(np.mean(cum_turn ** 2, axis=1))

    d_final = _rmsd(x_all, ref)
    r_final = _rg_batch(x_all)
    mca_final = _min_ca_batch(x_all, tri_i, tri_j)
    d_lo, d_hi = BANDS[band]
    dr_final = r_final - r0
    if stratum == "compact":
        rg_ok = (-RG_GAP[1] <= dr_final) & (dr_final <= -RG_GAP[0])
    else:
        rg_ok = (RG_GAP[0] <= dr_final) & (dr_final <= RG_GAP[1])
    elig = (d_lo <= d_final) & (d_final <= d_hi) & rg_ok & (mca_final >= MIN_CA_DIST)

    selected = []
    for j in np.flatnonzero(elig):
        selected.append((
            x_all[j].copy(),
            dict(
                band=band,
                stratum=stratum,
                draw=int(j),
                rmsd=float(d_final[j]),
                rg=float(r_final[j]),
                dr=float(dr_final[j]),
                abs_dr=float(abs(dr_final[j])),
                min_ca=float(mca_final[j]),
                accepted_moves=int(accepted_counts[j]),
                rms_turn_rad=float(rms_turns[j]),
            ),
        ))
    stats = dict(
        seed=int(seed),
        attempted=int(count),
        geometry_eligible=int(len(selected)),
        mean_accepted_moves=float(np.mean(accepted_counts)),
        mean_rms_turn_rad=float(np.mean(rms_turns)),
    )
    return selected, stats


def prepare(scratch, folder):
    scratch = Path(scratch)
    scratch.mkdir(parents=True, exist_ok=True)
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    raw = checked(POOL)
    require(digest(raw) == PIN, "sequence and spring source")
    prior = json.loads(gzip.decompress(raw))
    seq = {len(x["sequence"]): x["sequence"] for x in prior["items"]}
    springs = np.array(prior["springs"], float)
    lib = library(Path(scratch))

    selected_pairs, provenance = [], {}
    targets = list(PANELS["blind"].items())  # [("1vii", 36), ("1crn", 46), ("1pgb", 56)]
    for t_idx, (pid, n) in enumerate(targets):
        aa = np.array(seq[n], np.int32)
        data = properties(aa)
        ref = measured(pid)[1]
        r0 = float(_rg_batch(ref[None])[0])

        candidates = []
        gen_stats = {}
        for b_idx, band in enumerate(("near", "far")):
            for s_idx, stratum in enumerate(("compact", "extended")):
                seed = SEED_BASE + 1000 * t_idx + 100 * b_idx + 10 * s_idx
                cands, st = evolve_stratum(ref, aa, band, stratum, BUDGET[band][stratum], seed)
                candidates.extend(cands)
                gen_stats[f"{band}_{stratum}"] = st

        with ThreadPoolExecutor(4) as pool:
            costs = list(pool.map(lambda item: comfort(lib, aa, data, springs, item[0]), candidates))
        rows = [dict(meta, **c) for (_, meta), c in zip(candidates, costs, strict=True)]
        for key in gen_stats:
            band, stratum = key.split("_")
            gen_stats[key]["clash_le_18"] = sum(
                1 for r in rows if r["band"] == band and r["stratum"] == stratum and r["clash"] <= 18.0
            )

        pairs, balance = match_target(rows)
        archive = pack(dict(
            pid=pid,
            r0=r0,
            gen_stats=gen_stats,
            rows=rows,
            pairs=pairs,
            balance=balance,
            coordinates=[x.tolist() for x, _ in candidates],
        ))
        save(folder / f"{pid}.json.gz", archive)
        provenance[pid] = dict(
            sha256=digest(archive),
            r0=r0,
            gen_stats=gen_stats,
            balance=balance,
        )
        require(len(pairs) == N_PAIRS, f"{pid} expected {N_PAIRS} pairs, got {len(pairs)}")
        for pair in pairs:
            selected_pairs.append([
                (dict(sequence=seq[n], bb=candidates[i][0].tolist()),
                 dict(pid=pid, index=i, r0=r0, **rows[i]))
                for i in pair
            ])
        print(
            f"{pid} panel sealed: pairs={len(pairs)} ok={balance['ok']} "
            f"compact={balance['strata']['compact']['gates']} "
            f"extended={balance['strata']['extended']['gates']}",
            flush=True,
        )

    rng = np.random.Generator(np.random.PCG64(SHUFFLE_SEED))
    flat = [s for pair in selected_pairs for s in pair]
    require(len(flat) == 3 * 2 * N_PAIRS, "total panel count 144")
    shuffle = rng.permutation(len(flat)).tolist()
    inverse = np.argsort(shuffle)
    fixtures = [
        rng.permutation(inverse[2 * i:2 * i + 2]).tolist()
        for i in rng.permutation(len(selected_pairs))
    ]
    inputs = pack(dict(
        springs=springs.tolist(),
        items=[flat[i][0] for i in shuffle],
        fixtures=fixtures,
    ))
    save(folder / "inputs.json.gz", inputs)
    save(folder / "labels.json.gz", pack(dict(
        cases=[flat[i][1] for i in shuffle],
        provenance=provenance,
        input_sha256=digest(inputs),
    )))


if __name__ == "__main__":
    prepare(sys.argv[1], sys.argv[2])
