"""Disjoint matched-scale calibration of the blind compaction coefficient alpha
under kissing-number-bounded rational coordination r_sat (lang12).

Reads ONLY the archived anonymous `docs/audits/water-response/inputs.json.gz`
(pinned SHA-256), takes the same deterministic stride-6 subsample (24 geometries
across all three chain lengths, completely disjoint from the newly generated
evaluation panel), and matches the pooled RMS directional hinge slope of
1.60 * sum_g V_min(B_g, r_sat_g) to 1.60 * sum_g V_min(c_g, r_sat_g).
No native structures, labels, or new-panel inputs are read.
"""
import ctypes as ct
import gzip
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

from bend_model import properties
from contact_panel import digest, require
from fit_angles import angles
from funnel_model import initialize
from tip_archive import HERE, ROOT, checked
from tip_coarse import pose

WATER_INPUTS = ROOT / "docs/audits/water-response/inputs.json.gz"
WATER_PIN = "ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf"
SUBSAMPLE_STRIDE = 6


def build_backbone_lib(folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    out = folder / "backbone_model.so"
    if not out.exists():
        subprocess.run(
            ["clang++", "-std=c++17", "-O3", "-ffp-contract=off",
             "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared",
             str(HERE / "backbone_model.cpp"), "-o", str(out)],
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
    return lib


def eval_backbone_shell(lib, aa, data, xyz, need_hb=False):
    n = len(aa)
    b = np.empty(3 * n)
    s = np.empty(3 * n)
    r_unb = np.empty(3 * n)
    r_sat = np.empty(3 * n)
    off = np.empty(3)
    if need_hb:
        nh_arr = np.empty(1, np.int32)
        require(lib.backbone_nh(n, aa.ctypes.data, data.ctypes.data, nh_arr.ctypes.data) == 0, "backbone_nh")
        nh = int(nh_arr[0])
        hb_meta = np.empty((nh, 2), np.int32)
        hb_c = np.empty(nh)
        code = lib.backbone_shell(
            n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
            b.ctypes.data, s.ctypes.data, r_unb.ctypes.data, r_sat.ctypes.data,
            off.ctypes.data, hb_meta.ctypes.data, hb_c.ctypes.data,
        )
        require(code == 0, f"backbone_shell {code}")
        return b, s, r_unb, r_sat, off, hb_meta, hb_c
    code = lib.backbone_shell(
        n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
        b.ctypes.data, s.ctypes.data, r_unb.ctypes.data, r_sat.ctypes.data,
        off.ctypes.data, 0, 0,
    )
    require(code == 0, f"backbone_shell {code}")
    return b, s, r_unb, r_sat, off


def calibrate(coord_mode=2):
    raw = checked(WATER_INPUTS)
    require(digest(raw) == WATER_PIN, "archived water-response input pin")
    packet = json.loads(gzip.decompress(raw))
    springs = np.array(packet["springs"], float)
    items = packet["items"][::SUBSAMPLE_STRIDE]
    require(len(items) == 24, "calibration sample count")

    slopes_clr, slopes_blind = [], []
    by_len = {}
    with TemporaryDirectory() as td:
        lib = build_backbone_lib(Path(td))
        for item in items:
            aa = np.array(item["sequence"], np.int32)
            n = len(aa)
            data = properties(aa)
            t = initialize(lib, aa, data, springs, item["bb"])
            xyz = np.ascontiguousarray(pose(aa, t))
            b, _, r_unb, r_sat, _ = eval_backbone_shell(lib, aa, data, xyz)
            theta = angles(t["bb"])
            s_clr = np.empty(2 * n)
            s_blind = np.empty(2 * n)
            cnt = np.empty(1, np.int32)
            code = lib.backbone_slope_probe(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                b.ctypes.data, r_unb.ctypes.data, r_sat.ctypes.data,
                springs.ctypes.data, theta.ctypes.data,
                3, 0, int(coord_mode),
                s_clr.ctypes.data, s_blind.ctypes.data, cnt.ctypes.data,
            )
            require(code == 0 and int(cnt[0]) > 0, f"backbone_slope_probe failed {code}")
            m = int(cnt[0])
            sc = s_clr[:m].copy()
            sb = s_blind[:m].copy()
            slopes_clr.append(sc)
            slopes_blind.append(sb)
            by_len.setdefault(n, ([], []))
            by_len[n][0].append(sc)
            by_len[n][1].append(sb)

    all_clr = np.concatenate(slopes_clr)
    all_blind = np.concatenate(slopes_blind)
    rms_clr = float(np.sqrt(np.mean(all_clr ** 2)))
    rms_blind = float(np.sqrt(np.mean(all_blind ** 2)))
    require(rms_clr > 0.0 and rms_blind > 0.0, "degenerate calibration slopes")
    alpha = rms_clr / rms_blind
    per_length = {}
    for n, (lc, lb) in sorted(by_len.items()):
        rc = float(np.sqrt(np.mean(np.concatenate(lc) ** 2)))
        rb = float(np.sqrt(np.mean(np.concatenate(lb) ** 2)))
        per_length[str(n)] = dict(
            cases=len(lc),
            probes=int(sum(len(x) for x in lc)),
            rms_clr=rc,
            rms_blind=rb,
            ratio=rc / rb,
        )
    return dict(
        coord_mode=int(coord_mode),
        source=str(WATER_INPUTS.relative_to(ROOT)),
        source_sha256=WATER_PIN,
        stride=SUBSAMPLE_STRIDE,
        cases=len(items),
        total_probes=int(len(all_clr)),
        rms_clr=rms_clr,
        rms_blind=rms_blind,
        alpha=alpha,
        per_length=per_length,
    )


if __name__ == "__main__":
    res_sat = calibrate(2)
    res_unb = calibrate(1)
    require(abs(res_unb["alpha"] - 0.5439779091715874) < 1e-13, "unbounded calibration parity")
    print(json.dumps(dict(sat=res_sat, unb_parity=res_unb["alpha"]), indent=2))
