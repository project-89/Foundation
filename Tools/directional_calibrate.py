"""Disjoint amplitude-matched isotropic calibration and C++ library loader
for the Rung 31 directional water-occlusion + living HB/NP study.

Reads ONLY the archived anonymous `docs/audits/water-response/inputs.json.gz`
(pinned SHA-256), takes the same deterministic stride-6 subsample (24 geometries
across all three chain lengths, completely disjoint from the newly generated
evaluation panel), runs the neutral steric prepack (`fit_model.solve`), and
computes the exact amplitude-matching scale:

    alpha_iso = mean(E_polar_fwd) / mean(E_polar_iso)

where E_polar_m = 1.60 * sum_g max(B_m,g - I_g, 0).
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


def build_directional_lib(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    out = folder / "directional_model.so"
    if not out.exists():
        subprocess.run(
            ["clang++", "-std=c++17", "-O3", "-ffp-contract=off",
             "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared",
             str(HERE / "directional_model.cpp"), "-o", str(out)],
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
    lib.capacity_bessel_eval.argtypes = [i, p, p, p]
    lib.capacity_bessel_eval.restype = i
    lib.capacity_opt_eval.argtypes = [i, p, p, p, p]
    lib.capacity_opt_eval.restype = i
    lib.capacity_shell.argtypes = [i] + [p] * 7
    lib.capacity_shell.restype = i
    lib.capacity_run.argtypes = [i] + [p] * 7 + [i, i, i, i, i, i, d] + [p] * 13
    lib.capacity_run.restype = i
    lib.backbone_nh.argtypes = [i, p, p, p]
    lib.backbone_nh.restype = i
    lib.backbone_shell.argtypes = [i] + [p] * 10
    lib.backbone_shell.restype = i
    lib.backbone_slope_probe.argtypes = [i] + [p] * 8 + [i, i, i] + [p] * 3
    lib.backbone_slope_probe.restype = i
    lib.backbone_tangent_probe.argtypes = [i] + [p] * 8 + [i, i, i, i, i, d, i, d] + [p] * 3
    lib.backbone_tangent_probe.restype = i
    lib.backbone_run.argtypes = [i] + [p] * 8 + [i, i, i, i, i, i, i, i, d] + [p] * 15
    lib.backbone_run.restype = i
    lib.directional_counts.argtypes = [i, p, p, p, p]
    lib.directional_counts.restype = i
    lib.directional_shell.argtypes = [i] + [p] * 10
    lib.directional_shell.restype = i
    lib.directional_tangent_probe.argtypes = (
        [i] + [p] * 7 + [i] * 5 + [d, i, d] + [p] * 3
    )
    lib.directional_tangent_probe.restype = i
    lib.directional_run.argtypes = (
        [i] + [p] * 7 + [i] * 7 + [d] + [p] * 23
    )
    lib.directional_run.restype = i
    return lib


def directional_counts(lib, aa, data):
    n = len(aa)
    nh_arr = np.empty(1, np.int32)
    nnp_arr = np.empty(1, np.int32)
    code = lib.directional_counts(
        n, aa.ctypes.data, data.ctypes.data, nh_arr.ctypes.data, nnp_arr.ctypes.data
    )
    _require(code == 0, f"directional_counts {code}")
    return int(nh_arr[0]), int(nnp_arr[0])


def eval_directional_shell(lib, aa, data, xyz, need_edges=False):
    n = len(aa)
    shells = np.empty((3 * n, 8), float)
    offsets = np.empty(5, float)
    if need_edges:
        nh, n_np = directional_counts(lib, aa, data)
        hb_meta = np.empty((nh, 2), np.int32)
        hb_c = np.empty(nh, float)
        np_meta = np.empty((n_np, 4), np.int32)
        np_w = np.empty(n_np, float)
        np_c = np.empty(n_np, float)
        code = lib.directional_shell(
            n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
            shells.ctypes.data, offsets.ctypes.data,
            hb_meta.ctypes.data, hb_c.ctypes.data,
            np_meta.ctypes.data, np_w.ctypes.data, np_c.ctypes.data,
        )
        _require(code == 0, f"directional_shell {code}")
        return dict(
            b_iso=shells[:, 0].copy(),
            b_fwd=shells[:, 1].copy(),
            b_cone=shells[:, 2].copy(),
            b_hemi=shells[:, 3].copy(),
            b_rev=shells[:, 4].copy(),
            s_iso=shells[:, 5].copy(),
            s_fwd=shells[:, 6].copy(),
            r_sat=shells[:, 7].copy(),
            burial=float(offsets[0]),
            shielded=float(offsets[1]),
            np_cap_avg=float(offsets[2]),
            np_pair_eq=float(offsets[3]),
            hb_eq=float(offsets[4]),
            hb_meta=hb_meta,
            hb_c=hb_c,
            np_meta=np_meta,
            np_w=np_w,
            np_c=np_c,
        )
    code = lib.directional_shell(
        n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
        shells.ctypes.data, offsets.ctypes.data,
        0, 0, 0, 0, 0,
    )
    _require(code == 0, f"directional_shell {code}")
    return dict(
        b_iso=shells[:, 0].copy(),
        b_fwd=shells[:, 1].copy(),
        b_cone=shells[:, 2].copy(),
        b_hemi=shells[:, 3].copy(),
        b_rev=shells[:, 4].copy(),
        s_iso=shells[:, 5].copy(),
        s_fwd=shells[:, 6].copy(),
        r_sat=shells[:, 7].copy(),
        burial=float(offsets[0]),
        shielded=float(offsets[1]),
        np_cap_avg=float(offsets[2]),
        np_pair_eq=float(offsets[3]),
        hb_eq=float(offsets[4]),
    )


def calibrate_iso_amp():
    raw = checked(WATER_INPUTS)
    _require(_digest(raw) == WATER_PIN, "archived water-response input pin")
    packet = json.loads(gzip.decompress(raw))
    springs = np.array(packet["springs"], float)
    items = packet["items"][::SUBSAMPLE_STRIDE]
    _require(len(items) == 24, "calibration sample count")

    pol_iso_all, pol_fwd_all = [], []
    by_len = {}
    max_parity = 0.0
    with TemporaryDirectory() as td:
        lib = build_directional_lib(Path(td))
        for item in items:
            aa = np.array(item["sequence"], np.int32)
            n = len(aa)
            data = properties(aa)
            t = initialize(lib, aa, data, springs, item["bb"])
            idx = np.array([3 * int(i) + SLOTS.index(min(int(g), 5)) for i, g, *_ in t["sites"]])
            xyz = np.ascontiguousarray(pose(aa, t))
            sh = eval_directional_shell(lib, aa, data, xyz, need_edges=False)

            # Verify exact parity vs backbone_shell
            b_bb = np.empty(3 * n)
            s_bb = np.empty(3 * n)
            ru_bb = np.empty(3 * n)
            rs_bb = np.empty(3 * n)
            off_bb = np.empty(3)
            code = lib.backbone_shell(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                b_bb.ctypes.data, s_bb.ctypes.data, ru_bb.ctypes.data, rs_bb.ctypes.data,
                off_bb.ctypes.data, 0, 0,
            )
            _require(code == 0, f"backbone_shell parity {code}")
            max_parity = max(
                max_parity,
                float(np.max(np.abs(sh["b_iso"] - b_bb))),
                float(np.max(np.abs(sh["s_iso"] - s_bb))),
                float(np.max(np.abs(sh["r_sat"] - rs_bb))),
                abs(sh["burial"] - float(off_bb[0])),
                abs(sh["shielded"] - float(off_bb[1])),
                abs(sh["hb_eq"] - float(off_bb[2])),
                abs((sh["np_cap_avg"] + sh["np_pair_eq"]) - sh["shielded"]),
            )

            neutral = inherited_solve(lib, aa, data, springs, t, 0, (3, 0, False),
                                      detail=np.zeros((4, 12 + 12 * n)))
            I0 = np.asarray(neutral["I"], float)
            b_iso = sh["b_iso"][idx]
            b_fwd = sh["b_fwd"][idx]
            p_iso = float(WEIGHT * np.sum(np.maximum(b_iso - I0, 0.0)))
            p_fwd = float(WEIGHT * np.sum(np.maximum(b_fwd - I0, 0.0)))
            _require(abs(p_iso - float(neutral["polar"])) < 1e-10, "neutral polar parity")
            pol_iso_all.append(p_iso)
            pol_fwd_all.append(p_fwd)
            by_len.setdefault(n, ([], []))
            by_len[n][0].append(p_iso)
            by_len[n][1].append(p_fwd)

    _require(max_parity < 1e-12, f"shell parity drift {max_parity}")
    mean_iso = float(np.mean(pol_iso_all))
    mean_fwd = float(np.mean(pol_fwd_all))
    _require(mean_iso > 0.0 and mean_fwd > 0.0, "degenerate calibration polar energies")
    alpha_iso = mean_fwd / mean_iso
    per_length = {}
    for n, (li, lf) in sorted(by_len.items()):
        mi = float(np.mean(li))
        mf = float(np.mean(lf))
        per_length[str(n)] = dict(
            cases=len(li),
            mean_polar_iso=mi,
            mean_polar_fwd=mf,
            ratio=mf / mi,
        )
    return dict(
        source=str(WATER_INPUTS.relative_to(ROOT)),
        source_sha256=WATER_PIN,
        stride=SUBSAMPLE_STRIDE,
        cases=len(items),
        mean_polar_iso=mean_iso,
        mean_polar_fwd=mean_fwd,
        alpha_iso=alpha_iso,
        max_shell_parity_err=max_parity,
        per_length=per_length,
    )


if __name__ == "__main__":
    print(json.dumps(calibrate_iso_amp(), indent=2))
