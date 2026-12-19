"""Freshly seeded pure-geometry balanced over-compact / over-extended panel generator
for the Rung 31 split first-shell hydration + living-cap hydrophobic study.

Uses ONLY measured backbones, proper-fit C-alpha RMSD, C-alpha radius of gyration,
minimum non-local C-alpha distance (>= 3.2 A), and blind steric comfort prepacking
(`return_comfort`). Zero folding score, native contacts, or polar/HB rewards enter
panel generation or matching.

Disjoint from all prior studies:
- fold-capacity     used SEED_BASE = 89410000, SHUFFLE_SEED = 89419999.
- backbone-binding  used SEED_BASE = 89510000, SHUFFLE_SEED = 89519999.
- directional-shell used SEED_BASE = 89610000, SHUFFLE_SEED = 89619999.
- hydration-shell   uses SEED_BASE = 89710000, SHUFFLE_SEED = 89719999.
"""
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
from pathlib import Path
import sys

import numpy as np

from backbone_match import N_PAIRS, match_target
from bend_model import properties
from capacity_panel import _rg_batch, evolve_stratum
from check_elastic_results import measured
from contact_panel import PANELS, digest, require
from return_panel import PIN, POOL
from return_worker import comfort, library
from tip_archive import checked, pack, save

SEED_BASE = 89710000
SHUFFLE_SEED = 89719999
PRIOR_SEED_BASES = (89410000, 89510000, 89610000)
PRIOR_SHUFFLE_SEEDS = (89419999, 89519999, 89619999)

# Globally uniform draw budgets across all three targets (zero target-specific tuning).
BUDGET = dict(
    near=dict(compact=512, extended=512),
    far=dict(compact=2048, extended=1024),
)


def generated_seeds(seed_base):
    return {
        int(seed_base) + 1000 * t_idx + 100 * b_idx + 10 * s_idx
        for t_idx in range(3)
        for b_idx in range(2)
        for s_idx in range(2)
    }


def match_and_seal_targets(target_pools, springs, folder, seed_base, shuffle_seed):
    """Match pre-computed per-target candidate pools and seal blind `inputs.json.gz`
    plus separate `labels.json.gz` and per-target archive files.

    Factored out so off-panel tests can exercise the exact production adapter on
    archived candidate pools without touching fresh production seeds.
    """
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    selected_pairs, provenance = [], {}

    for entry in target_pools:
        pid = entry["pid"]
        sequence = entry["sequence"]
        r0 = float(entry["r0"])
        gen_stats = {k: dict(v) for k, v in entry["gen_stats"].items()}
        rows = entry["rows"]
        coords = entry["coordinates"]
        require(len(rows) == len(coords), f"{pid} rows/coordinates length mismatch")

        for key in gen_stats:
            band, stratum = key.split("_")
            gen_stats[key]["clash_le_18"] = sum(
                1 for r in rows if r["band"] == band and r["stratum"] == stratum and r["clash"] <= 18.0
            )

        pairs, balance = match_target(rows)
        archive = pack(dict(
            pid=pid,
            r0=r0,
            seed_base=int(seed_base),
            gen_stats=gen_stats,
            rows=rows,
            pairs=pairs,
            balance=balance,
            coordinates=[np.asarray(x, float).tolist() for x in coords],
        ))
        save(folder / f"{pid}.json.gz", archive)
        provenance[pid] = dict(
            sha256=digest(archive),
            r0=r0,
            seed_base=int(seed_base),
            gen_stats=gen_stats,
            matching=balance,
        )
        require(len(pairs) == N_PAIRS, f"{pid} expected {N_PAIRS} pairs, got {len(pairs)}")
        for pair in pairs:
            selected_pairs.append([
                (dict(sequence=sequence, bb=np.asarray(coords[i], float).tolist()),
                 dict(target=pid, index=int(i), r0=r0, **rows[i]))
                for i in pair
            ])
        print(
            f"{pid} panel sealed: pairs={len(pairs)} ok={balance['ok']} "
            f"compact={balance['strata']['compact']['gates']} "
            f"extended={balance['strata']['extended']['gates']} "
            f"pooled={balance['pooled']['gates']}",
            flush=True,
        )

    rng = np.random.Generator(np.random.PCG64(int(shuffle_seed)))
    flat = [s for pair in selected_pairs for s in pair]
    require(len(flat) == 2 * len(target_pools) * N_PAIRS, "total panel count mismatch")
    shuffle = rng.permutation(len(flat)).tolist()
    inverse = np.argsort(shuffle)
    pairs_out = [
        rng.permutation(inverse[2 * i:2 * i + 2]).tolist()
        for i in rng.permutation(len(selected_pairs))
    ]

    # Strict blind packet: ONLY springs, anonymous items ({sequence, bb}), and unoriented pairs.
    # Neither seed_base nor shuffle_seed may ever enter inputs.json.gz.
    inputs_blob = pack(dict(
        springs=np.asarray(springs, float).tolist(),
        items=[flat[i][0] for i in shuffle],
        pairs=pairs_out,
    ))
    labels_blob = pack(dict(
        input_sha256=digest(inputs_blob),
        seed_base=int(seed_base),
        shuffle_seed=int(shuffle_seed),
        cases=[flat[i][1] for i in shuffle],
        provenance=provenance,
    ))
    save(folder / "inputs.json.gz", inputs_blob)
    save(folder / "labels.json.gz", labels_blob)
    return digest(inputs_blob), digest(labels_blob)


def prepare(scratch, folder, seed_base=SEED_BASE, shuffle_seed=SHUFFLE_SEED):
    cur_seeds = generated_seeds(seed_base)
    for prior in PRIOR_SEED_BASES:
        require(cur_seeds.isdisjoint(generated_seeds(prior)), f"seed overlap with {prior}")
    require(int(shuffle_seed) not in PRIOR_SHUFFLE_SEEDS, "shuffle seed overlap with prior study")

    scratch = Path(scratch)
    scratch.mkdir(parents=True, exist_ok=True)
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    raw = checked(POOL)
    require(digest(raw) == PIN, "sequence and spring source")
    prior = json.loads(gzip.decompress(raw))
    seq = {len(x["sequence"]): x["sequence"] for x in prior["items"]}
    springs = np.array(prior["springs"], float)
    lib = library(scratch)

    target_pools = []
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
                seed = int(seed_base) + 1000 * t_idx + 100 * b_idx + 10 * s_idx
                cands, st = evolve_stratum(ref, aa, band, stratum, BUDGET[band][stratum], seed)
                candidates.extend(cands)
                gen_stats[f"{band}_{stratum}"] = st

        with ThreadPoolExecutor(4) as pool:
            costs = list(pool.map(lambda item: comfort(lib, aa, data, springs, item[0]), candidates))
        rows = [dict(meta, **c) for (_, meta), c in zip(candidates, costs, strict=True)]
        target_pools.append(dict(
            pid=pid,
            sequence=seq[n],
            r0=r0,
            gen_stats=gen_stats,
            rows=rows,
            coordinates=[x for x, _ in candidates],
        ))

    return match_and_seal_targets(target_pools, springs, folder, seed_base, shuffle_seed)


if __name__ == "__main__":
    prepare(Path(sys.argv[1]), Path(sys.argv[2]))
