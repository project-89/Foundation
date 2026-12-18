"""Disjoint matched-scale calibration of the blind compaction coefficient alpha.

Reads ONLY the already-archived, anonymous `docs/audits/water-response/inputs.json.gz`
(pinned SHA-256), takes a deterministic stride subsample (24 geometries across all three
chain lengths, completely disjoint from the newly generated balanced evaluation panel),
and matches the pooled RMS directional hinge slope of 1.60 * sum_g V_min(B_g, r_g)
to 1.60 * sum_g V_min(c_g, r_g) over all allowable single-angle probes.
No native structures, labels, or new-panel inputs are read.
"""
import gzip
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np

from bend_model import properties
from contact_panel import digest, encode, require
from fit_angles import angles
from funnel_model import initialize
from test_capacity_model import build_capacity_lib, eval_shell
from tip_archive import ROOT, checked
from tip_coarse import pose

WATER_INPUTS = ROOT / "docs/audits/water-response/inputs.json.gz"
WATER_PIN = "ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf"
SUBSAMPLE_STRIDE = 6  # 144 / 6 = 24 anonymous archived geometries


def calibrate():
    raw = checked(WATER_INPUTS)
    require(digest(raw) == WATER_PIN, "archived water-response input pin")
    packet = json.loads(gzip.decompress(raw))
    springs = np.array(packet["springs"], float)
    items = packet["items"][::SUBSAMPLE_STRIDE]
    require(len(items) == 24, "calibration sample count")

    slopes_clr, slopes_blind = [], []
    by_len = {}
    with TemporaryDirectory() as td:
        lib = build_capacity_lib(Path(td))
        for item in items:
            aa = np.array(item["sequence"], np.int32)
            n = len(aa)
            data = properties(aa)
            t = initialize(lib, aa, data, springs, item["bb"])
            xyz = np.ascontiguousarray(pose(aa, t))
            b, _, r, _ = eval_shell(lib, aa, data, xyz)
            theta = angles(t["bb"])
            s_clr = np.empty(2 * n)
            s_blind = np.empty(2 * n)
            cnt = np.empty(1, np.int32)
            code = lib.capacity_slope_probe(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                b.ctypes.data, r.ctypes.data, springs.ctypes.data, theta.ctypes.data,
                3, 0, s_clr.ctypes.data, s_blind.ctypes.data, cnt.ctypes.data,
            )
            require(code == 0 and int(cnt[0]) > 0, f"slope probe failed {code}")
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
    res = calibrate()
    print(json.dumps(res, indent=2))
