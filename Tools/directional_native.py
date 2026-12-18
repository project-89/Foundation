"""Post-seal Measured Native-Fold Stability Diagnostic for the Rung 31 directional-shell study.

Runs STRICTLY AFTER `choices.json.gz` is sealed, completely outside the blind worker.
Passes the three measured native backbones (1VII, 1CRN, 1PGB) through the identical
12-arm x 3-start x 8-move physics solver (rebuilding all side chains from sequence and
backbone geometry) and verifies exact trajectories, dual checkpoints (move 4 / sweep 32
and move 8 / sweep 64), and Gate C native-stability criteria.
"""
from pathlib import Path
from statistics import fmean
import sys
from tempfile import TemporaryDirectory

import numpy as np

from check_collective_return import align, read
from check_elastic_results import measured
from contact_panel import PANELS, digest, encode, require
from directional_calibrate import build_directional_lib
from directional_verify import analyze_moves, shape_metrics, verify_trial
from directional_worker import ARMS, ISO_AMP_SCALE, PRIMARY_ARM, predict
from tip_archive import checked, pack, save


def _ckpt_metrics(bb, ref, start_rg):
    rmsd, ds, rg, abs_d_rg = shape_metrics(bb, ref)
    return dict(
        rmsd_drift=float(rmsd),
        d_shape=float(ds),
        rg=float(rg),
        d_rg=float(rg - start_rg),
        abs_d_rg=float(abs_d_rg),
    )


def run_native_diagnostic(folder, iso_amp=None):
    folder = Path(folder)
    # Enforce post-seal ordering: choices.json.gz MUST already exist and pass SHA-256 check.
    seal = read(folder / "choices.json.gz")
    scale = float(seal["iso_amp_scale"]) if iso_amp is None else float(iso_amp)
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
        lib = build_directional_lib(Path(td))
        for pid, n in PANELS["blind"].items():
            ref = measured(pid)[1]
            require(len(ref) == n, f"measured length mismatch for {pid}")
            item = dict(sequence=seq_by_len[n], bb=ref.tolist())
            row = predict(lib, springs, item, scale)
            raw_rows[pid] = row

            t = row["initial"]
            _, _, start_rg, _ = shape_metrics(ref, ref)
            arms_summary = {}
            for arm, cfg in ARMS.items():
                trials = row["arms"][arm]
                for k, tr in enumerate(trials):
                    errs, _ = verify_trial(t, tr, cfg, scale)
                    for ek, ev in errs.items():
                        max_errors[ek] = max(max_errors.get(ek, 0.0), float(ev))

                def _build_ckpt(nested=None):
                    st_com = row["starts" if nested is None else "mid_starts"][arm]
                    st_iso = row["starts_iso" if nested is None else "mid_starts_iso"][arm]
                    st_own = row["starts_own" if nested is None else "mid_starts_own"][arm]
                    all_m = []
                    for k, tr in enumerate(trials):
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
                path = analyze_moves(t, trials[pick_end], cfg, ref, scale)
                arms_summary[arm] = dict(
                    end=_build_ckpt(nested=None),
                    mid=_build_ckpt(nested="mid"),
                    moves=path,
                )

            a1_end = arms_summary[PRIMARY_ARM]["end"]
            a4_end = arms_summary["single_fwd_hb_live_np_live"]["end"]
            a1_mid = arms_summary[PRIMARY_ARM]["mid"]
            a4_mid = arms_summary["single_fwd_hb_live_np_live"]["mid"]

            gate_c_end = (
                a1_end["common"]["rmsd_drift"] < a4_end["common"]["rmsd_drift"]
                and a1_end["common"]["abs_d_rg"] < a4_end["common"]["abs_d_rg"]
            )
            gate_c_mid = (
                a1_mid["common"]["rmsd_drift"] < a4_mid["common"]["rmsd_drift"]
                and a1_mid["common"]["abs_d_rg"] < a4_mid["common"]["abs_d_rg"]
            )
            gate_c_avg3_end = (
                a1_end["avg3"]["rmsd_drift"] < a4_end["avg3"]["rmsd_drift"]
                and a1_end["avg3"]["abs_d_rg"] < a4_end["avg3"]["abs_d_rg"]
            )
            gate_c_iso_end = (
                a1_end["iso"]["rmsd_drift"] < a4_end["iso"]["rmsd_drift"]
                and a1_end["iso"]["abs_d_rg"] < a4_end["iso"]["abs_d_rg"]
            )

            summary_targets[pid] = dict(
                n_res=n,
                start_rg=float(start_rg),
                neutral_polar_iso=float(row["neutral"]["polar_iso"]),
                neutral_polar_fwd=float(row["neutral"]["polar_fwd"]),
                neutral_clash=float(row["neutral"]["clash"]),
                neutral_hb_eq=float(t["terms"]["hb"]),
                arms=arms_summary,
                gate_C_native_end=bool(gate_c_end),
                gate_C_native_mid=bool(gate_c_mid),
                gate_C_native_avg3_end=bool(gate_c_avg3_end),
                gate_C_native_iso_end=bool(gate_c_iso_end),
            )

    traj_blob = pack(raw_rows)
    save(folder / "native_trajectories.json.gz", traj_blob)
    out = dict(
        iso_amp_scale=scale,
        choices_sha256=digest(checked(folder / "choices.json.gz")),
        trajectories_sha256=digest(traj_blob),
        targets=summary_targets,
        all_targets_gate_C_native_end=all(
            summary_targets[pid]["gate_C_native_end"] for pid in ("1vii", "1crn", "1pgb")
        ),
        all_targets_gate_C_native_mid=all(
            summary_targets[pid]["gate_C_native_mid"] for pid in ("1vii", "1crn", "1pgb")
        ),
        all_targets_gate_C_native_avg3_end=all(
            summary_targets[pid]["gate_C_native_avg3_end"] for pid in ("1vii", "1crn", "1pgb")
        ),
        all_targets_gate_C_native_iso_end=all(
            summary_targets[pid]["gate_C_native_iso_end"] for pid in ("1vii", "1crn", "1pgb")
        ),
        max_errors=max_errors,
    )
    save(folder / "native.json", encode(out))
    return out


if __name__ == "__main__":
    run_native_diagnostic(sys.argv[1])
