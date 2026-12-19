"""Disjoint amplitude-matched calibration and C++ library loader for the Rung 31
split first-shell hydration & living-cap hydrophobic study (`docs/audits/hydration-shell`).

Reads ONLY the archived anonymous `docs/audits/water-response/inputs.json.gz`
(pinned SHA-256), takes the deterministic stride-6 subsample (24 geometries across
all three chain lengths, completely disjoint from the freshly seeded evaluation
panel), runs the neutral steric prepack (`fit_model.solve`), and computes BOTH
aggregate neutral polar amplitude ratios:

    alpha_bb  = sum(E_BB_fs40) / sum(E_BB_iso)
    alpha_all = sum(E_polar_split_fs40) / sum(E_polar_iso)

where E_polar = 1.60 * sum_g max(B_g - I_g, 0) and BB restricts to g % 3 in {0, 1}.
No native structures, labels, or new-panel inputs are read.
"""
import ctypes as ct
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

from bend_model import properties
from fit_model import SLOTS, solve as inherited_solve
from funnel_model import initialize
from tip_archive import HERE, ROOT, checked
from tip_coarse import pose


def _digest(blob):
    return hashlib.sha256(blob).hexdigest()


def _require(cond, msg):
    if not cond:
        raise ValueError(msg)


WATER_INPUTS = ROOT / "docs/audits/water-response/inputs.json.gz"
WATER_PIN = "ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf"
SUBSAMPLE_STRIDE = 6
WEIGHT = 1.60


def build_hydration_lib(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    out = folder / "hydration_model.so"
    if not out.exists():
        subprocess.run(
            ["clang++", "-std=c++17", "-O3", "-ffp-contract=off",
             "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared",
             str(HERE / "hydration_model.cpp"), "-o", str(out)],
            check=True,
        )
    lib = ct.CDLL(str(out))
    i, d, p = ct.c_int, ct.c_double, ct.c_void_p
    lib.funnel_offset.argtypes = [i] + [p] * 6
    lib.funnel_offset.restype = i
    lib.fit_run.argtypes = [i] + [p] * 6 + [i, i, i, i] + [p] * 10
    lib.fit_run.restype = i
    lib.return_run.argtypes = [*lib.fit_run.argtypes, p]
    lib.return_run.restype = i
    lib.directional_shell.argtypes = [i] + [p] * 10
    lib.directional_shell.restype = i
    lib.hydration_counts.argtypes = [i, p, p, p, p]
    lib.hydration_counts.restype = i
    lib.hydration_shell.argtypes = [i] + [p] * 10
    lib.hydration_shell.restype = i
    lib.hydration_tangent_probe.argtypes = (
        [i] + [p] * 6 + [i] * 6 + [d, d, i, d] + [p] * 6
    )
    lib.hydration_tangent_probe.restype = i
    lib.hydration_run.argtypes = (
        [i] + [p] * 6 + [i] * 8 + [d, d] + [p] * 23
    )
    lib.hydration_run.restype = i
    return lib


def hydration_counts(lib, aa, data):
    n = len(aa)
    nh_arr = np.empty(1, np.int32)
    nnp_arr = np.empty(1, np.int32)
    code = lib.hydration_counts(
        n, aa.ctypes.data, data.ctypes.data, nh_arr.ctypes.data, nnp_arr.ctypes.data
    )
    _require(code == 0, f"hydration_counts {code}")
    return int(nh_arr[0]), int(nnp_arr[0])


def compose_burial(bb_shell, sc_shell, sh):
    """Compose full 3*n burial vector from (bb_shell, sc_shell) and ShellState dict."""
    b_iso = np.asarray(sh["b_iso"], float)
    b_fwd = np.asarray(sh["b_fwd"], float)
    b_fs40 = np.asarray(sh["b_fs40"], float)
    out = np.full(len(b_iso), -1.0, float)
    active = b_iso >= 0.0
    idx = np.arange(len(b_iso))
    bb_m = active & ((idx % 3) != 2)
    sc_m = active & ((idx % 3) == 2)
    bb_src = b_fs40 if bb_shell == 2 else (b_fwd if bb_shell == 1 else b_iso)
    sc_src = b_fwd if sc_shell == 1 else b_iso
    out[bb_m] = bb_src[bb_m]
    out[sc_m] = sc_src[sc_m]
    return out


def eval_hydration_shell(lib, aa, data, xyz, need_edges=False):
    n = len(aa)
    shells = np.empty((3 * n, 8), float)
    offsets = np.empty(5, float)
    if need_edges:
        nh, n_np = hydration_counts(lib, aa, data)
        hb_meta = np.empty((nh, 2), np.int32)
        hb_c = np.empty(nh, float)
        np_meta = np.empty((n_np, 4), np.int32)
        np_w = np.empty((n_np, 2), float)
        np_c = np.empty(n_np, float)
        code = lib.hydration_shell(
            n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
            shells.ctypes.data, offsets.ctypes.data,
            hb_meta.ctypes.data, hb_c.ctypes.data,
            np_meta.ctypes.data, np_w.ctypes.data, np_c.ctypes.data,
        )
        _require(code == 0, f"hydration_shell {code}")
        return dict(
            b_iso=shells[:, 0].copy(),
            b_fwd=shells[:, 1].copy(),
            b_fs40=shells[:, 2].copy(),
            b_fs35=shells[:, 3].copy(),
            b_rev=shells[:, 4].copy(),
            s_iso=shells[:, 5].copy(),
            s_fs40=shells[:, 6].copy(),
            s_fwd=shells[:, 7].copy(),
            burial=float(offsets[0]),
            shielded=float(offsets[1]),
            np_cap_eq=float(offsets[2]),
            np_pair_eq=float(offsets[3]),
            hb_eq=float(offsets[4]),
            hb_meta=hb_meta,
            hb_c=hb_c,
            np_meta=np_meta,
            np_w_full=np_w[:, 0].copy(),
            np_w_avg=np_w[:, 1].copy(),
            np_c=np_c,
        )
    code = lib.hydration_shell(
        n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
        shells.ctypes.data, offsets.ctypes.data,
        0, 0, 0, 0, 0,
    )
    _require(code == 0, f"hydration_shell {code}")
    return dict(
        b_iso=shells[:, 0].copy(),
        b_fwd=shells[:, 1].copy(),
        b_fs40=shells[:, 2].copy(),
        b_fs35=shells[:, 3].copy(),
        b_rev=shells[:, 4].copy(),
        s_iso=shells[:, 5].copy(),
        s_fs40=shells[:, 6].copy(),
        s_fwd=shells[:, 7].copy(),
        burial=float(offsets[0]),
        shielded=float(offsets[1]),
        np_cap_eq=float(offsets[2]),
        np_pair_eq=float(offsets[3]),
        hb_eq=float(offsets[4]),
    )


def calibrate_amplitudes():
    raw = checked(WATER_INPUTS)
    _require(_digest(raw) == WATER_PIN, "archived water-response input pin")
    packet = json.loads(gzip.decompress(raw))
    springs = np.array(packet["springs"], float)
    items = packet["items"][::SUBSAMPLE_STRIDE]
    _require(len(items) == 24, "calibration sample count")

    sum_bb_iso = sum_bb_fs40 = 0.0
    sum_all_iso = sum_all_split = 0.0
    by_len = {}
    max_parity = 0.0

    with TemporaryDirectory() as td:
        lib = build_hydration_lib(Path(td))
        for item in items:
            aa = np.array(item["sequence"], np.int32)
            n = len(aa)
            data = properties(aa)
            bb = item["bb"]
            t = initialize(lib, aa, data, springs, bb)
            xyz = np.ascontiguousarray(pose(aa, t), float)
            sh = eval_hydration_shell(lib, aa, data, xyz)
            active = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]], dtype=int)
            _require(len(active) == len(t["sites"]), "active site count")

            # Verify exact parity vs directional_shell on shared fields
            d_sh = np.empty((3 * n, 8), float)
            d_off = np.empty(5, float)
            code = lib.directional_shell(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                d_sh.ctypes.data, d_off.ctypes.data, 0, 0, 0, 0, 0,
            )
            _require(code == 0, f"directional_shell parity {code}")
            max_parity = max(
                max_parity,
                float(np.max(np.abs(sh["b_iso"] - d_sh[:, 0]))),
                float(np.max(np.abs(sh["b_fwd"] - d_sh[:, 1]))),
                float(np.max(np.abs(sh["b_rev"] - d_sh[:, 4]))),
                float(np.max(np.abs(sh["s_iso"] - d_sh[:, 5]))),
                float(np.max(np.abs(sh["s_fwd"] - d_sh[:, 6]))),
                abs(sh["burial"] - float(d_off[0])),
                abs(sh["shielded"] - float(d_off[1])),
                abs(sh["np_cap_eq"] - float(d_off[2])),
                abs(sh["np_pair_eq"] - float(d_off[3])),
                abs(sh["hb_eq"] - float(d_off[4])),
            )

            b_iso_t = sh["b_iso"][active]
            b_fs40_t = sh["b_fs40"][active]
            b_split_t = compose_burial(2, 1, sh)[active]

            neu = inherited_solve(lib, aa, data, springs, t, 0, (3, 0, False),
                                  detail=np.zeros((4, 12 + 12 * n)))
            I_vec = np.asarray(neu["I"], float)
            bb_mask = (active % 3) != 2

            e_bb_iso = float(WEIGHT * np.sum(np.maximum(b_iso_t[bb_mask] - I_vec[bb_mask], 0.0)))
            e_bb_fs40 = float(WEIGHT * np.sum(np.maximum(b_fs40_t[bb_mask] - I_vec[bb_mask], 0.0)))
            e_all_iso = float(WEIGHT * np.sum(np.maximum(b_iso_t - I_vec, 0.0)))
            e_all_split = float(WEIGHT * np.sum(np.maximum(b_split_t - I_vec, 0.0)))
            _require(abs(e_all_iso - float(neu["polar"])) < 1e-10, "neutral polar parity")

            sum_bb_iso += e_bb_iso
            sum_bb_fs40 += e_bb_fs40
            sum_all_iso += e_all_iso
            sum_all_split += e_all_split
            by_len.setdefault(n, []).append((e_bb_iso, e_bb_fs40, e_all_iso, e_all_split))

    _require(max_parity < 1e-10, f"b_iso parity drift {max_parity}")
    alpha_bb = float(sum_bb_fs40 / sum_bb_iso)
    alpha_all = float(sum_all_split / sum_all_iso)
    _require(0.05 < alpha_bb < 1.0 and 0.05 < alpha_all < 1.0,
             f"out-of-range calibration ratios: bb={alpha_bb}, all={alpha_all}")
    per_len = {
        str(k): dict(
            n=len(v),
            mean_bb_iso=float(np.mean([x[0] for x in v])),
            mean_bb_fs40=float(np.mean([x[1] for x in v])),
            alpha_bb=float(sum(x[1] for x in v) / sum(x[0] for x in v)),
            mean_all_iso=float(np.mean([x[2] for x in v])),
            mean_all_split=float(np.mean([x[3] for x in v])),
            alpha_all=float(sum(x[3] for x in v) / sum(x[2] for x in v)),
        )
        for k, v in sorted(by_len.items())
    }
    return dict(
        input_path=str(WATER_INPUTS.relative_to(ROOT)),
        input_sha256=WATER_PIN,
        subsample_stride=SUBSAMPLE_STRIDE,
        n_geometries=len(items),
        alpha_bb=alpha_bb,
        alpha_all=alpha_all,
        sum_bb_iso=float(sum_bb_iso),
        sum_bb_fs40=float(sum_bb_fs40),
        sum_all_iso=float(sum_all_iso),
        sum_all_split=float(sum_all_split),
        max_b_iso_parity=float(max_parity),
        by_length=per_len,
    )


if __name__ == "__main__":
    print(json.dumps(calibrate_amplitudes(), indent=2, sort_keys=True))
