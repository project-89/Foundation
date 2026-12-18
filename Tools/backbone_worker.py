"""Blind candidate-only inference worker for the Rung 31 backbone-binding study.

Receives ONLY shuffled anonymous backbones, sequences, common springs, and
unoriented pair indices. No target IDs, compact/extended labels, native
coordinates, native contacts, or neural models ever enter this process.
"""
from concurrent.futures import ThreadPoolExecutor
import gzip
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

from backbone_calibrate import build_backbone_lib, eval_backbone_shell
from bend_model import properties
from fit_angles import angles
from fit_model import SLOTS, solve as inherited_solve
from funnel_model import initialize
from test_capacity_model import scipy_vmin
from tip_archive import checked, pack, save
from tip_coarse import pose


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


# Frozen matched-scale coefficient for the saturated blind compaction control,
# calibrated once on the disjoint archived water-response geometry pool
# (backbone_calibrate.py, coord_mode=2 / lang12).
BLIND_ALPHA_SAT = 0.41138713015862033

WEIGHT = 1.60
HB_WEIGHT = 22.0
R_CAP = 12.0

# (motion_code, coord_mode, site_law, site_init, site_live, hb_mode)
# motion_code: 3 = block crankshaft (spans 4,8,12), 4 = single open torsion (phi/psi)
# coord_mode:  0 = R6, 1 = UNB (n_local + S), 2 = SAT (lang12)
# site_law:    0 = LAG, 1 = CLR, 2 = EQ, 3 = BLIND
# site_init:   0 = high uniform K*(0.88,6), 1 = warm (8 r=6 sweeps from K0)
# site_live:   0 = frozen, 1 = living
# hb_mode:     0 = HELD, 1 = EQ, 2 = FIXED_WARM, 3 = LIVE_WARM
ARMS = {
    # Primary schedule: fresh-water single-angle motion (11 arms)
    "single_hb_held_r6_lag_live_high":     (4, 0, 0, 0, 1, 0),
    "single_hb_held_unb_clr_live_warm":    (4, 1, 1, 1, 1, 0),
    "single_hb_held_sat_clr_live_warm":    (4, 2, 1, 1, 1, 0),
    "single_hb_live_r6_lag_live_high":     (4, 0, 0, 0, 1, 3),
    "single_hb_live_unb_clr_live_warm":    (4, 1, 1, 1, 1, 3),
    "single_hb_live_sat_clr_live_warm":    (4, 2, 1, 1, 1, 3),  # PRIMARY
    "single_hb_eq_sat_clr_live_warm":      (4, 2, 1, 1, 1, 1),
    "single_hb_fixed_sat_clr_live_warm":   (4, 2, 1, 1, 1, 2),
    "single_hb_live_sat_clr_fixed_warm":   (4, 2, 1, 1, 0, 3),
    "single_hb_live_sat_clr_eq":           (4, 2, 2, 0, 0, 3),
    "single_hb_live_sat_blind_live_warm":  (4, 2, 3, 1, 1, 3),
    # Secondary motion replication: block crankshaft (3 arms)
    "block_hb_held_sat_clr_live_warm":     (3, 2, 1, 1, 1, 0),
    "block_hb_live_unb_clr_live_warm":     (3, 1, 1, 1, 1, 3),
    "block_hb_live_sat_clr_live_warm":     (3, 2, 1, 1, 1, 3),
}


def _ca_rg(bb):
    ca = np.asarray(bb, float)[:, 1, :]
    c = ca - ca.mean(axis=0, keepdims=True)
    return float(np.sqrt(np.mean(np.sum(c * c, axis=1))))


def _extract_hits(mat):
    return [
        [i // 3, SLOTS[i % 3], j // 3, SLOTS[j % 3], float(mat[i, j])]
        for i, j in np.argwhere(mat > 0.0).tolist()
    ]


def _n_local_for_sites(sites, n_res):
    res_i = np.array([int(z[0]) for z in sites], dtype=int)
    return np.minimum(2, res_i) + np.minimum(2, (n_res - 1) - res_i)


def _r_tanh(n_local, s_raw):
    nl = np.asarray(n_local, float)
    s = np.asarray(s_raw, float)
    H = R_CAP - nl
    return nl + H * np.tanh(s / H)


def _starts_by(rows, key):
    return {
        arm: min(range(len(trials)), key=lambda k: trials[k][key])
        for arm, trials in rows.items()
    }


def solve_arm(lib, aa, data, springs, t, b_full, r_unb_full, r_sat_full, idx, n_local,
              original_off, nh, start, cfg, blind_alpha):
    n = len(aa)
    motion, coord_mode, site_law, site_init, site_live, hb_mode = cfg
    xyz = np.ascontiguousarray(pose(aa, t))
    theta = angles(t["bb"])
    values = np.empty(8)
    state = np.empty(n, np.int32)
    coord = np.zeros((n, 10, 3))
    names = np.zeros((n, 10), dtype="S5")
    field = np.zeros((3 * n, 4))
    bb = np.empty((n, 4, 3))
    result = np.empty_like(theta)
    hits = np.zeros((3 * n, 3 * n))
    init_hits = np.zeros((3 * n, 3 * n))
    trace = np.empty(97)
    steps = np.zeros((4, 3))
    ledger = np.zeros((4, 20 + 12 * n))
    history = np.zeros((4, 2, 3 + 15 * n))
    hb_meta = np.empty((nh, 2), np.int32)
    hb_trace = np.empty((nh, 7))

    code = lib.backbone_run(
        n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
        b_full.ctypes.data, r_unb_full.ctypes.data, r_sat_full.ctypes.data,
        springs.ctypes.data, theta.ctypes.data,
        start, 3, motion, coord_mode, site_law, site_init, site_live, hb_mode, float(blind_alpha),
        values.ctypes.data, state.ctypes.data, coord.ctypes.data, names.ctypes.data,
        field.ctypes.data, bb.ctypes.data, result.ctypes.data, hits.ctypes.data,
        trace.ctypes.data, steps.ctypes.data, ledger.ctypes.data, history.ctypes.data,
        init_hits.ctypes.data, hb_meta.ctypes.data, hb_trace.ctypes.data,
    )
    require(code == 0, f"backbone_run error {code}")
    require(
        np.isfinite(values).all()
        and np.isfinite(trace).all()
        and np.isfinite(steps).all()
        and np.isfinite(ledger).all()
        and np.isfinite(history).all()
        and np.isfinite(hb_trace).all(),
        "nonfinite backbone output",
    )
    clash, polar, internal, lag, v_eq, solvent, hb_eq_shift, hb_lag = values.tolist()
    require(abs(sum(values) - trace[-1]) < 1e-7 and float(np.max(np.diff(trace))) <= 1e-8, "descent")
    require(lag >= -1e-8 and hb_lag >= -1e-8, "nonnegative lag")
    if site_law == 2:
        require(lag == 0.0, "site eq lag zero")
    if hb_mode in (0, 1):
        require(hb_lag == 0.0, "hb held/eq lag zero")
    if (not site_live) and site_law != 2 and hb_mode != 3:
        require(np.array_equal(trace[2::3], trace[3::3]), "fully frozen trace check")

    drift = float(np.linalg.norm(bb - xyz[:, :4], axis=2).max())
    require(float(steps[:, 1].max()) <= 0.4 + 1e-12 and drift <= float(steps[:, 1].sum()) + 1e-8, "move guard")

    # History layout: (4, 2, 3 + 15*n) -> [burial, shielded, hb_eq, b(3n), s_raw(3n), r_sat(3n), I(3n), K(3n)]
    fld = history[:, :, 3:].reshape(4, 2, 5, 3 * n)[:, :, :, idx]
    if site_law != 2:
        require(np.array_equal(fld[:, 0, 4], fld[:, 1, 4]), "site K changed across backbone step")
    require(np.array_equal(fld[:-1, 1, 0], fld[1:, 0, 0]), "B changed during fixed-bb sweeps")
    require(np.array_equal(fld[:-1, 1, 1], fld[1:, 0, 1]), "S changed during fixed-bb sweeps")
    require(np.array_equal(fld[:-1, 1, 2], fld[1:, 0, 2]), "r_sat changed during fixed-bb sweeps")
    require(float(np.max(np.abs(history[0, 0, :3] - original_off))) < 1e-8, "initial shell/hb_eq match")

    # Lossless sparse compression of HB edge trajectories
    touched_mask = np.any(hb_trace[:, :5] > 0.0, axis=1)
    untouched_mask = ~touched_mask
    n_unt = int(untouched_mask.sum())
    if n_unt > 0:
        u_k0 = hb_trace[untouched_mask, 5]
        u_kend = hb_trace[untouched_mask, 6]
        require(np.all(u_k0 == u_k0[0]) and np.all(u_kend == u_kend[0]), "untouched hb K uniformity")
        k0_unt, kend_unt = float(u_k0[0]), float(u_kend[0])
    else:
        k0_unt, kend_unt = 0.0, 0.0

    hb_touched = [
        [int(e), int(hb_meta[e, 0]), int(hb_meta[e, 1])] + hb_trace[e].tolist()
        for e in np.flatnonzero(touched_mask)
    ]
    hb_untouched = dict(
        n_edges=int(nh),
        n_untouched=n_unt,
        k0_untouched=k0_unt,
        k_end_untouched=kend_unt,
    )

    shell = dict(
        offsets=(history[:, 1, :2] - history[0, 0, :2]).tolist(),
        hb_eq=history[:, 1, 2].tolist(),
        exposure=fld[:, 1, 0].tolist(),
        s_raw=fld[:, 1, 1].tolist(),
        r_sat=fld[:, 1, 2].tolist(),
        I=fld[:, :, 3].tolist(),
        K=fld[:, :, 4].tolist(),
    )

    # Common endpoint & diagnostic equilibrium recognition readouts
    b_end = fld[-1, 1, 0]
    s_end = fld[-1, 1, 1]
    r_sat_end = fld[-1, 1, 2]
    r_unb_end = field[idx, 2]
    r_tanh_end = _r_tanh(n_local, s_end)
    I_end = field[idx, 0]
    c_end = np.minimum(b_end, I_end)

    hb_eq0 = float(t["terms"]["hb"])
    hb_eq_end = float(history[-1, 1, 2])
    v_sat_end = float(WEIGHT * np.sum(scipy_vmin(c_end, r_sat_end)))
    v_unb_end = float(WEIGHT * np.sum(scipy_vmin(c_end, r_unb_end)))
    v_tanh_end = float(WEIGHT * np.sum(scipy_vmin(c_end, r_tanh_end)))
    v_blind_end = float(WEIGHT * blind_alpha * np.sum(scipy_vmin(b_end, r_sat_end)))

    base_inherited = t["eq"] - sum(t["terms"][k] for k in ("clash", "polar", "disulfide"))
    base_decomp = base_inherited - hb_eq0 - t["terms"]["directional"]
    m_end = base_decomp + clash + polar + solvent + internal
    hb_own_end = hb_eq0 if hb_mode == 0 else hb_eq_end

    score_common = float(m_end + hb_eq_end + v_sat_end)
    score_own = float(m_end + hb_own_end + v_eq)
    score_inherited = float(base_inherited + clash + polar + v_eq + solvent + internal + hb_eq_shift)

    return dict(
        score_common=score_common,
        score_own=score_own,
        score_common_no_hb=float(m_end + v_sat_end),
        score_common_held_hb=float(m_end + hb_eq0 + v_sat_end),
        score_common_r6=float(m_end + hb_eq_end),
        score_common_unb=float(m_end + hb_eq_end + v_unb_end),
        score_common_tanh12=float(m_end + hb_eq_end + v_tanh_end),
        score_common_blind=float(m_end + hb_eq_end + v_blind_end),
        score_inherited=score_inherited,
        clash=clash,
        polar=polar,
        v_eq=v_eq,
        solvent=solvent,
        internal=internal,
        lag=lag,
        hb_eq_end=hb_eq_end,
        hb_eq_shift=hb_eq_shift,
        hb_lag=hb_lag,
        drift=drift,
        trace=trace.tolist(),
        steps=steps.tolist(),
        hits=_extract_hits(hits),
        init_hits=_extract_hits(init_hits),
        I=I_end.tolist(),
        K=field[idx, 1].tolist(),
        r_unb=r_unb_end.tolist(),
        r_sat=r_sat_end.tolist(),
        state=state.tolist(),
        bb=bb.tolist(),
        angles=result.tolist(),
        moves=ledger.tolist(),
        shell=shell,
        hb_touched=hb_touched,
        hb_untouched=hb_untouched,
    )


def predict(lib, springs, item, blind_alpha=BLIND_ALPHA_SAT):
    require(set(item) == {"bb", "sequence"}, "anonymous case schema")
    require(blind_alpha > 0.0 and np.isfinite(blind_alpha), "blind_alpha must be > 0")
    aa = np.array(item["sequence"], np.int32)
    n, data = len(aa), properties(aa)
    t = initialize(lib, aa, data, springs, item["bb"])
    idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])
    n_local = _n_local_for_sites(t["sites"], n)
    xyz0 = np.ascontiguousarray(pose(aa, t))
    b_full, s_full, r_unb_full, r_sat_full, off0, hb_meta0, _ = eval_backbone_shell(
        lib, aa, data, xyz0, need_hb=True
    )
    nh = len(hb_meta0)
    original_off = np.array([t["terms"]["burial"], t["terms"]["shielded"], t["terms"]["hb"]])
    require(float(np.max(np.abs(off0 - original_off))) < 1e-8, "shell/hb_eq init parity")
    t["s_raw"] = s_full[idx].tolist()
    t["r_unb"] = r_unb_full[idx].tolist()
    t["r_sat"] = r_sat_full[idx].tolist()
    t["nh"] = int(nh)

    rows = {
        arm: [
            solve_arm(lib, aa, data, springs, t, b_full, r_unb_full, r_sat_full, idx, n_local,
                      original_off, nh, k, cfg, blind_alpha)
            for k in range(3)
        ]
        for arm, cfg in ARMS.items()
    }

    # Static steric prepack readout (no backbone motion, no K updates)
    neutral = inherited_solve(lib, aa, data, springs, t, 0, (3, 0, False),
                              detail=np.zeros((4, 12 + 12 * n)))
    for key in ("trace", "steps", "K", "lag"):
        neutral.pop(key)
    b0 = b_full[idx]
    s0 = s_full[idx]
    r_unb0 = r_unb_full[idx]
    r_sat0 = r_sat_full[idx]
    r_tanh0 = _r_tanh(n_local, s0)
    I0 = np.asarray(neutral["I"], float)
    c0 = np.minimum(b0, I0)

    hb_eq0 = float(t["terms"]["hb"])
    m0 = float(neutral["score"] - hb_eq0 - t["terms"]["directional"])
    v_sat0 = float(WEIGHT * np.sum(scipy_vmin(c0, r_sat0)))
    v_unb0 = float(WEIGHT * np.sum(scipy_vmin(c0, r_unb0)))
    v_tanh0 = float(WEIGHT * np.sum(scipy_vmin(c0, r_tanh0)))
    v_blind0 = float(WEIGHT * blind_alpha * np.sum(scipy_vmin(b0, r_sat0)))

    neutral["score_common"] = float(m0 + hb_eq0 + v_sat0)
    neutral["score_common_no_hb"] = float(m0 + v_sat0)
    neutral["score_common_r6"] = float(m0 + hb_eq0)
    neutral["score_common_unb"] = float(m0 + hb_eq0 + v_unb0)
    neutral["score_common_tanh12"] = float(m0 + hb_eq0 + v_tanh0)
    neutral["score_common_blind"] = float(m0 + hb_eq0 + v_blind0)
    neutral["score_inherited"] = float(neutral["score"])
    neutral["rg"] = _ca_rg(item["bb"])

    starts_common = _starts_by(rows, "score_common")
    starts_own = _starts_by(rows, "score_own")

    return dict(
        initial=t,
        arms=rows,
        starts=starts_common,
        starts_own=starts_own,
        neutral=neutral,
    )


def choose_all(rows, fixtures):
    # Primary sealed choices use starts_common; own-law choices use starts_own.
    common_modes = (
        ("common", "score_common"),
        ("common_no_hb", "score_common_no_hb"),
        ("common_held_hb", "score_common_held_hb"),
        ("common_r6", "score_common_r6"),
        ("common_unb", "score_common_unb"),
        ("common_tanh12", "score_common_tanh12"),
        ("common_blind", "score_common_blind"),
    )
    out = {m: {} for m, _ in common_modes}
    out["own"] = {}
    out["inherited"] = {}
    for mode, key in common_modes:
        for arm in ARMS:
            def val(i, a=arm, k=key):
                return rows[i]["arms"][a][rows[i]["starts"][a]][k]
            out[mode][arm] = [min(pair, key=val) for pair in fixtures]
    for arm in ARMS:
        def val_own(i, a=arm):
            return rows[i]["arms"][a][rows[i]["starts_own"][a]]["score_own"]
        def val_inh(i, a=arm):
            return rows[i]["arms"][a][rows[i]["starts_own"][a]]["score_inherited"]
        out["own"][arm] = [min(pair, key=val_own) for pair in fixtures]
        out["inherited"][arm] = [min(pair, key=val_inh) for pair in fixtures]

    out["neutral"] = {
        k: [min(pair, key=lambda i, f=k: rows[i]["neutral"][f]) for pair in fixtures]
        for k in (
            "score_common", "score_common_no_hb", "score_common_r6",
            "score_common_unb", "score_common_tanh12", "score_common_blind",
            "score_inherited",
        )
    }
    out["rg_baseline"] = dict(
        prefer_compact=[min(pair, key=lambda i: rows[i]["neutral"]["rg"]) for pair in fixtures],
        prefer_extended=[min(pair, key=lambda i: -rows[i]["neutral"]["rg"]) for pair in fixtures],
    )
    return out


def run(scratch, source, dest, blind_alpha=None):
    alpha = BLIND_ALPHA_SAT if blind_alpha is None else float(blind_alpha)
    raw = checked(Path(source))
    packet = json.loads(gzip.decompress(raw))
    require(set(packet) == {"springs", "items", "fixtures"}, "inference schema")
    fixtures = packet["fixtures"]
    require(
        all(len(x) == 2 for x in fixtures)
        and sorted(i for x in fixtures for i in x) == list(range(len(packet["items"]))),
        "pair schedule",
    )
    lib = build_backbone_lib(Path(scratch))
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
