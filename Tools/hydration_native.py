"""Post-seal Measured Native-Fold Stability Diagnostic for the Rung 31 hydration-shell study.

Runs STRICTLY AFTER `choices.json.gz` is sealed, completely outside the blind worker.
Passes the three measured native backbones (1VII, 1CRN, 1PGB) through the identical
12-arm x 3-start x 8-move physics solver (rebuilding all side chains from sequence and
backbone geometry) and verifies exact trajectories, dual checkpoints (move 4 / sweep 32
and move 8 / sweep 64), and Gate C native-stability criteria (Primary Arm 1 strictly
beats BOTH Arm 2 `split_iso` AND Arm 4 `uniform_fwd` on BOTH `rmsd_drift` AND `abs_d_rg`
on EACH of the 3 targets, for BOTH common-selected AND 3-start-averaged starts).
"""
from pathlib import Path
from statistics import fmean
import sys
from tempfile import TemporaryDirectory

import numpy as np

from check_collective_return import align, read
from check_elastic_results import measured
from contact_panel import PANELS, digest, encode, require
from hydration_calibrate import build_hydration_lib
from hydration_verify import analyze_moves, shape_metrics, verify_trial
from hydration_worker import ALPHA_ALL, ALPHA_BB, ARMS, PRIMARY_ARM, predict
from tip_archive import checked, pack, save


def _ckpt_metrics(bb, ref, start_rg):
    rmsd, ds, rg, abs_d_rg, rg_sq, ds_sq = shape_metrics(bb, ref)
    return dict(
        rmsd_drift=float(rmsd),
        d_shape=float(ds),
        rg=float(rg),
        d_rg=float(rg - start_rg),
        abs_d_rg=float(abs_d_rg),
        rg_sq=float(rg_sq),
        ds_sq=float(ds_sq),
    )


def run_native_diagnostic(folder, alpha_bb=None, alpha_all=None):
    folder = Path(folder)
    # Enforce post-seal ordering: choices.json.gz MUST already exist and pass SHA-256 check.
    seal = read(folder / "choices.json.gz")
    a_bb = float(seal["alpha_bb"]) if alpha_bb is None else float(alpha_bb)
    a_all = float(seal["alpha_all"]) if alpha_all is None else float(alpha_all)
    inputs = read(folder / "inputs.json.gz")
    require(
        seal["input_sha256"] == digest(checked(folder / "inputs.json.gz")),
        "native diagnostic requires sealed inputs",
    )

    springs = np.array(inputs["springs"], float)
    seq_by_len = {len(it["sequence"]): it["sequence"] for it in inputs["items"]}

    raw_rows = {}
    summary_targets = {}
    max_errors = {}

    with TemporaryDirectory(dir=folder) as td:
        lib = build_hydration_lib(Path(td))
        for pid, n in PANELS["blind"].items():
            ref = measured(pid)[1]
            require(len(ref) == n, f"measured length mismatch for {pid}")
            item = dict(sequence=seq_by_len[n], bb=ref.tolist())
            aa = np.array(seq_by_len[n], np.int32)
            row = predict(lib, springs, item, a_bb, a_all)
            raw_rows[pid] = row

            t = row["initial"]
            _, _, start_rg, _, _, _ = shape_metrics(ref, ref)
            arms_summary = {}
            for arm, cfg in ARMS.items():
                trials = row["arms"][arm]
                for tr in trials:
                    errs, _ = verify_trial(t, aa, tr, cfg, a_bb, a_all)
                    for ek, ev in errs.items():
                        max_errors[ek] = max(max_errors.get(ek, 0.0), float(ev))

                def _build_ckpt(nested=None):
                    st_com = row["starts" if nested is None else "mid_starts"][arm]
                    st_iso = row["starts_iso" if nested is None else "mid_starts_iso"][arm]
                    st_own = row["starts_own" if nested is None else "mid_starts_own"][arm]
                    all_m = []
                    for tr in trials:
                        rec = tr if nested is None else tr[nested]
                        m = _ckpt_metrics(rec["bb"], ref, start_rg)
                        steps = np.asarray(tr["steps"], float)
                        sl = slice(None) if nested is None else slice(0, 4)
                        m["accepted_moves"] = int(np.sum(steps[sl, 2] > 0.0))
                        m["peak_max"] = float(np.max(steps[sl, 1]))
                        m["travel"] = float(align(rec["bb"], ref))
                        m["polar"] = float(rec["polar"])
                        m["clash"] = float(rec["clash"])
                        m["hb_eq_end"] = float(rec["hb_eq_end"])
                        m["hb_lag"] = float(rec["hb_lag"])
                        m["np_lag"] = float(rec["np_lag"])
                        m["np_pair_lag"] = float(rec["np_pair_lag"])
                        m["score_common"] = float(rec["score_common"])
                        all_m.append(m)
                    return dict(
                        start_common=int(st_com),
                        start_iso=int(st_iso),
                        start_own=int(st_own),
                        common=all_m[st_com],
                        iso=all_m[st_iso],
                        own=all_m[st_own],
                        all_starts=all_m,
                        avg3=dict(
                            rmsd_drift=fmean(x["rmsd_drift"] for x in all_m),
                            d_shape=fmean(x["d_shape"] for x in all_m),
                            d_rg=fmean(x["d_rg"] for x in all_m),
                            abs_d_rg=fmean(x["abs_d_rg"] for x in all_m),
                            max_rmsd_drift=max(x["rmsd_drift"] for x in all_m),
                            accepted_moves=fmean(x["accepted_moves"] for x in all_m),
                        ),
                    )

                pick_end = row["starts"][arm]
                path = analyze_moves(t, aa, trials[pick_end], cfg, ref, a_bb, a_all)
                arms_summary[arm] = dict(
                    end=_build_ckpt(nested=None),
                    mid=_build_ckpt(nested="mid"),
                    moves=path,
                )

            def _beats_pair(ckpt_key, sel_key):
                a1 = arms_summary[PRIMARY_ARM][ckpt_key][sel_key]
                a2 = arms_summary["split_iso_hb_live_np_live_cap_live"][ckpt_key][sel_key]
                a4 = arms_summary["uniform_fwd_hb_live_np_live_cap_live"][ckpt_key][sel_key]
                return bool(
                    a1["rmsd_drift"] < a2["rmsd_drift"]
                    and a1["abs_d_rg"] < a2["abs_d_rg"]
                    and a1["rmsd_drift"] < a4["rmsd_drift"]
                    and a1["abs_d_rg"] < a4["abs_d_rg"]
                )

            c_com_end = _beats_pair("end", "common")
            c_avg3_end = _beats_pair("end", "avg3")
            c_end = bool(c_com_end and c_avg3_end)

            c_com_mid = _beats_pair("mid", "common")
            c_avg3_mid = _beats_pair("mid", "avg3")
            c_mid = bool(c_com_mid and c_avg3_mid)

            c_iso_end = _beats_pair("end", "iso")
            c_own_end = _beats_pair("end", "own")

            summary_targets[pid] = dict(
                length=int(n),
                start_rg=float(start_rg),
                neutral_clash=float(row["neutral"]["clash"]),
                neutral_polar_split_fs40=float(row["neutral"]["polar_split_fs40"]),
                neutral_polar_split_iso=float(row["neutral"]["polar_split_iso"]),
                neutral_polar_iso=float(row["neutral"]["polar_iso"]),
                neutral_polar_fwd=float(row["neutral"]["polar_fwd"]),
                neutral_burial=float(t["terms"]["burial"]),
                neutral_shielded=float(t["terms"]["shielded"]),
                neutral_hb_eq=float(t["hb_eq"]),
                arms=arms_summary,
                gate_C_native_common_end=c_com_end,
                gate_C_native_avg3_end=c_avg3_end,
                gate_C_native_end=c_end,
                gate_C_native_mid=c_mid,
                gate_C_native_iso_end=c_iso_end,
                gate_C_native_own_end=c_own_end,
            )

    traj_blob = pack(raw_rows)
    save(folder / "native_trajectories.json.gz", traj_blob)

    native_summary = dict(
        choices_sha256=digest(checked(folder / "choices.json.gz")),
        trajectories_sha256=digest(traj_blob),
        alpha_bb=a_bb,
        alpha_all=a_all,
        max_errors=max_errors,
        targets=summary_targets,
        all_targets_gate_C_native_end=all(v["gate_C_native_end"] for v in summary_targets.values()),
        all_targets_gate_C_native_mid=all(v["gate_C_native_mid"] for v in summary_targets.values()),
        all_targets_gate_C_native_common_end=all(v["gate_C_native_common_end"] for v in summary_targets.values()),
        all_targets_gate_C_native_avg3_end=all(v["gate_C_native_avg3_end"] for v in summary_targets.values()),
        all_targets_gate_C_native_iso_end=all(v["gate_C_native_iso_end"] for v in summary_targets.values()),
        all_targets_gate_C_native_own_end=all(v["gate_C_native_own_end"] for v in summary_targets.values()),
    )
    save(folder / "native.json", encode(native_summary))
    return native_summary


if __name__ == "__main__":
    run_native_diagnostic(Path(sys.argv[1]))
