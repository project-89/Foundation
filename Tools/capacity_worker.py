"""Blind candidate-only inference worker for the Rung 31 fold-capacity study.

Receives ONLY shuffled anonymous backbones, sequences, common springs, and
unoriented pair indices. No target IDs, compact/extended labels, native
coordinates, native contacts, or neural models ever enter this process.
"""
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct
import gzip
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

from bend_model import properties
from fit_angles import angles
from fit_model import SLOTS, solve as inherited_solve, start_choices
from funnel_model import initialize
from test_capacity_model import build_capacity_lib, eval_shell, scipy_vmin
from tip_archive import checked, pack, save
from tip_coarse import pose


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def require(cond, msg):
    if not cond:
        raise ValueError(msg)

# Frozen matched-scale coefficient for the blind compaction control, calibrated
# once on the disjoint archived water-response geometry pool (capacity_calibrate.py).
BLIND_ALPHA = 0.5439779091715874

# (motion_code, law_id, init_mode, living)
# motion_code: 3 = block crankshaft (spans 4,8,12), 4 = single open torsion (phi/psi)
# law_id: 0=R6_LAG, 1=R6_OMIT, 2=REFF_LAG, 3=REFF_CLR, 4=REFF_EQ, 5=BLIND_COMP
# init_mode: 0=high uniform K0=K*(0.88,6), 1=warm (8 inherited r=6 sweeps from K0)
ARMS = {
    # Primary schedule: fresh-water single-angle motion (9 arms)
    "single_r6_lag_live_high":     (4, 0, 0, True),
    "single_r6_omit_live_high":    (4, 1, 0, True),
    "single_reff_lag_live_high":   (4, 2, 0, True),
    "single_reff_clr_live_high":   (4, 3, 0, True),
    "single_reff_clr_fixed_high":  (4, 3, 0, False),
    "single_reff_clr_live_warm":   (4, 3, 1, True),
    "single_reff_clr_fixed_warm":  (4, 3, 1, False),
    "single_reff_clr_eq":          (4, 4, 0, False),
    "single_blind_comp_live_warm": (4, 5, 1, True),
    # Secondary replication: fresh-water block crankshaft motion (5 arms)
    "block_r6_lag_live_high":      (3, 0, 0, True),
    "block_reff_clr_live_warm":    (3, 3, 1, True),
    "block_reff_clr_fixed_warm":   (3, 3, 1, False),
    "block_reff_clr_eq":           (3, 4, 0, False),
    "block_blind_comp_live_warm":  (3, 5, 1, True),
}

WEIGHT = 1.60


def _ca_rg(bb):
    ca = np.asarray(bb, float)[:, 1, :]
    c = ca - ca.mean(axis=0, keepdims=True)
    return float(np.sqrt(np.mean(np.sum(c * c, axis=1))))


def _extract_hits(mat):
    return [
        [i // 3, SLOTS[i % 3], j // 3, SLOTS[j % 3], float(mat[i, j])]
        for i, j in np.argwhere(mat > 0.0).tolist()
    ]


def solve_arm(lib, aa, data, springs, t, b_full, r_full, idx, original_off, start, cfg, blind_alpha):
    n = len(aa)
    motion, law, init_mode, living = cfg
    xyz = np.ascontiguousarray(pose(aa, t))
    theta = angles(t["bb"])
    values = np.empty(6)
    state = np.empty(n, np.int32)
    coord = np.zeros((n, 10, 3))
    names = np.zeros((n, 10), dtype="S5")
    field = np.zeros((3 * n, 3))
    bb = np.empty((n, 4, 3))
    result = np.empty_like(theta)
    hits = np.zeros((3 * n, 3 * n))
    init_hits = np.zeros((3 * n, 3 * n))
    trace = np.empty(97)
    steps = np.zeros((4, 3))
    ledger = np.zeros((4, 16 + 12 * n))
    history = np.zeros((4, 2, 2 + 12 * n))

    code = lib.capacity_run(
        n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
        b_full.ctypes.data, r_full.ctypes.data, springs.ctypes.data, theta.ctypes.data,
        start, 3, motion, int(living), int(law), int(init_mode), float(blind_alpha),
        values.ctypes.data, state.ctypes.data, coord.ctypes.data, names.ctypes.data,
        field.ctypes.data, bb.ctypes.data, result.ctypes.data, hits.ctypes.data,
        trace.ctypes.data, steps.ctypes.data, ledger.ctypes.data, history.ctypes.data,
        init_hits.ctypes.data,
    )
    require(code == 0, f"capacity_run error {code}")
    require(
        np.isfinite(values).all()
        and np.isfinite(trace).all()
        and np.isfinite(steps).all()
        and np.isfinite(ledger).all()
        and np.isfinite(history).all(),
        "nonfinite capacity output",
    )
    clash, polar, internal, lag, v_eq, solvent = values.tolist()
    require(abs(sum(values) - trace[-1]) < 1e-7 and float(np.max(np.diff(trace))) <= 1e-8, "descent")
    require(lag >= -1e-8 and (living or law == 4 or np.array_equal(trace[2::3], trace[3::3])), "lag or fixed")
    if law == 4:
        require(lag == 0.0, "eq lag zero")
    drift = float(np.linalg.norm(bb - xyz[:, :4], axis=2).max())
    require(float(steps[:, 1].max()) <= 0.4 + 1e-12 and drift <= float(steps[:, 1].sum()) + 1e-8, "move guard")

    # History layout: (4, 2, 2 + 12*n) -> [burial, shielded, b(3n), r(3n), I(3n), K(3n)]
    fld = history[:, :, 2:].reshape(4, 2, 4, 3 * n)[:, :, :, idx]
    if law != 4:
        require(np.array_equal(fld[:, 0, 3], fld[:, 1, 3]), "K changed across backbone step")
    require(np.array_equal(fld[:-1, 1, 0], fld[1:, 0, 0]), "B changed during fixed-bb sweeps")
    require(np.array_equal(fld[:-1, 1, 1], fld[1:, 0, 1]), "r_eff changed during fixed-bb sweeps")
    require(float(np.max(np.abs(history[0, 0, :2] - original_off))) < 1e-8, "initial solvent match")

    shell = dict(
        offsets=(history[:, 1, :2] - history[0, 0, :2]).tolist(),
        exposure=fld[:, 1, 0].tolist(),
        r_eff=fld[:, 1, 1].tolist(),
        I=fld[:, :, 2].tolist(),
        K=fld[:, :, 3].tolist(),
    )

    base_inherited = t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide"))
    base_decomp = base_inherited - t["terms"]["hb"] - t["terms"]["directional"]
    base_no_opp = base_decomp - t["terms"]["opposite"]
    eq_terms = clash + polar + v_eq + solvent + internal

    return dict(
        score=float(base_inherited + eq_terms),
        score_decomp=float(base_decomp + eq_terms),
        score_no_opp=float(base_no_opp + eq_terms),
        clash=clash,
        polar=polar,
        v_eq=v_eq,
        solvent=solvent,
        internal=internal,
        lag=lag,
        drift=drift,
        trace=trace.tolist(),
        steps=steps.tolist(),
        hits=_extract_hits(hits),
        init_hits=_extract_hits(init_hits),
        I=field[idx, 0].tolist(),
        K=field[idx, 1].tolist(),
        r_eff=field[idx, 2].tolist(),
        state=state.tolist(),
        bb=bb.tolist(),
        angles=result.tolist(),
        moves=ledger.tolist(),
        shell=shell,
    )


def predict(lib, springs, item, blind_alpha=BLIND_ALPHA):
    require(set(item) == {"bb", "sequence"}, "anonymous case schema")
    require(blind_alpha > 0.0 and np.isfinite(blind_alpha), "blind_alpha must be calibrated > 0")
    aa = np.array(item["sequence"], np.int32)
    n, data = len(aa), properties(aa)
    t = initialize(lib, aa, data, springs, item["bb"])
    idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])
    xyz0 = np.ascontiguousarray(pose(aa, t))
    b_full, s_full, r_full, off0 = eval_shell(lib, aa, data, xyz0)
    original_off = np.array([t["terms"][k] for k in ("burial", "shielded")])
    require(float(np.max(np.abs(off0 - original_off))) < 1e-8, "shell offset init parity")
    t["r_eff"] = r_full[idx].tolist()
    t["s_raw"] = s_full[idx].tolist()

    rows = {
        arm: [
            solve_arm(lib, aa, data, springs, t, b_full, r_full, idx, original_off, k, cfg, blind_alpha)
            for k in range(3)
        ]
        for arm, cfg in ARMS.items()
    }

    # Common steric prepack static readout (no trajectory or K updates)
    neutral = inherited_solve(lib, aa, data, springs, t, 0, (3, 0, False),
                              detail=np.zeros((4, 12 + 12 * n)))
    for key in ("trace", "steps", "K", "lag"):
        neutral.pop(key)
    b0 = b_full[idx]
    r0 = r_full[idx]
    I0 = np.asarray(neutral["I"], float)
    c0 = np.minimum(b0, I0)
    v_clr0 = float(WEIGHT * np.sum(scipy_vmin(c0, r0)))
    v_blind0 = float(WEIGHT * blind_alpha * np.sum(scipy_vmin(b0, r0)))
    hb_dir = t["terms"]["hb"] + t["terms"]["directional"]
    neutral["score_decomp"] = float(neutral["score"] - hb_dir)
    neutral["score_clr"] = float(neutral["score"] + v_clr0)
    neutral["score_clr_decomp"] = float(neutral["score"] - hb_dir + v_clr0)
    neutral["score_blind_decomp"] = float(neutral["score"] - hb_dir + v_blind0)
    neutral["rg"] = _ca_rg(item["bb"])

    starts = start_choices(rows)
    # Verify restart selection is identical under inherited, decomp, and no_opp scores!
    for arm, trials in rows.items():
        s_dec = int(np.argmin([r["score_decomp"] for r in trials]))
        s_nop = int(np.argmin([r["score_no_opp"] for r in trials]))
        require(starts[arm] == s_dec == s_nop, f"restart selection offset invariance {arm}")

    return dict(initial=t, arms=rows, starts=starts, neutral=neutral)


def choose_all(rows, fixtures):
    out = dict(decomp={}, inherited={}, no_opp={})
    for mode, key in (("decomp", "score_decomp"), ("inherited", "score"), ("no_opp", "score_no_opp")):
        for arm in ARMS:
            def val(i, a=arm, k=key):
                return rows[i]["arms"][a][rows[i]["starts"][a]][k]
            out[mode][arm] = [min(pair, key=val) for pair in fixtures]
    out["neutral"] = {
        k: [min(pair, key=lambda i, f=k: rows[i]["neutral"][f]) for pair in fixtures]
        for k in ("score", "score_decomp", "score_clr", "score_clr_decomp", "score_blind_decomp")
    }
    out["rg_baseline"] = dict(
        prefer_compact=[min(pair, key=lambda i: rows[i]["neutral"]["rg"]) for pair in fixtures],
        prefer_extended=[min(pair, key=lambda i: -rows[i]["neutral"]["rg"]) for pair in fixtures],
    )
    return out


def run(scratch, source, dest, blind_alpha=None):
    alpha = BLIND_ALPHA if blind_alpha is None else float(blind_alpha)
    raw = checked(Path(source))
    packet = json.loads(gzip.decompress(raw))
    require(set(packet) == {"springs", "items", "fixtures"}, "inference schema")
    fixtures = packet["fixtures"]
    require(
        all(len(x) == 2 for x in fixtures)
        and sorted(i for x in fixtures for i in x) == list(range(len(packet["items"]))),
        "pair schedule",
    )
    lib = build_capacity_lib(Path(scratch))
    springs = np.array(packet["springs"], float)
    with ThreadPoolExecutor(4) as pool:
        rows = []
        for row in pool.map(lambda x: predict(lib, springs, x, alpha), packet["items"]):
            rows.append(row)
            if len(rows) % 12 == 0:
                print("anonymous cases", len(rows), flush=True)
    folder = Path(dest)
    shards = []
    for j in range(4):
        body = pack(rows[j::4])
        save(folder / f"trajectories-{j}.json.gz", body)
        shards.append(digest(body))
    save(
        folder / "choices.json.gz",
        pack(dict(
            input_sha256=digest(raw),
            blind_alpha=alpha,
            shards=shards,
            choices=choose_all(rows, fixtures),
        )),
    )


if __name__ == "__main__":
    run(*sys.argv[1:])
