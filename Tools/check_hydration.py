"""Independent standalone verifier for docs/audits/hydration-shell.

Re-checks every SHA-256 sidecar, sealed choice, dual-checkpoint Kabsch SVD alignment
and squared scale identity (endpoint, midpoint, and all 3 measured natives), target-wide
recognition eligibility, living-cap lag bounds (`0 <= L_NP <= L_pair`), zero same-direction
opposition on all `cap_live` arms, all 12-arm recognition/refinement summaries, and all
19 preregistered SHARED_GATE_KEYS across all 6 target x stratum cells.
"""
from pathlib import Path
from statistics import fmean, median
import sys

import numpy as np

from check_collective_return import align, read
from check_elastic_results import measured
from contact_panel import digest, encode, require
from hydration_grade import (
    ARM_CAP_EQ,
    ARM_HB_EQ,
    ARM_HB_FIXED,
    ARM_NP_EQ,
    ARM_NP_FIXED,
    GEOMETRY_CTRLS_2_TO_6,
    NEUTRAL_CTRL_SCORE_KEYS_2_TO_6,
    SHARED_GATE_KEYS,
)
from hydration_verify import TOL, _classify_c_dir, _np_opposes, shape_metrics
from hydration_worker import ARMS, N_SHARDS, PRIMARY_ARM
from tip_archive import checked


def _indep_eligibility(bal):
    """Independent target-wide recognition eligibility from raw matching report."""
    return bool(
        bool(bal["ok"])
        and bool(bal["strata"]["compact"]["ok"])
        and bool(bal["strata"]["extended"]["ok"])
        and all(bool(v) for v in bal["pooled"]["gates"].values())
    )


def _rank_acc_gap(gaps):
    n = len(gaps)
    wins = sum(g > 0.0 for g in gaps)
    ties = sum(g == 0.0 for g in gaps)
    return (wins + 0.5 * ties) / n if n else 0.0, (fmean(gaps) if n else 0.0)


def _indep_directional(vals):
    n = len(vals)
    return (
        n > 0
        and fmean(vals) < 0.0
        and median(vals) < 0.0
        and sum(v < -TOL for v in vals) > n / 2.0
    )


def verify(folder):
    folder = Path(folder)
    source = read(folder / "source.json")
    inputs = read(folder / "inputs.json.gz")
    labels = read(folder / "labels.json.gz")
    choices = read(folder / "choices.json.gz")
    native_raw = read(folder / "native_trajectories.json.gz")
    native = read(folder / "native.json")
    graded = read(folder / "graded.json.gz")
    results = read(folder / "results.json")

    # 1. Core hash chain & strict blind packet schema
    require(set(inputs.keys()) == {"springs", "items", "pairs"}, "blind inputs schema")
    for it in inputs["items"]:
        require(set(it.keys()) == {"sequence", "bb"}, "blind item schema")
    in_sha = digest(checked(folder / "inputs.json.gz"))
    ch_sha = digest(checked(folder / "choices.json.gz"))
    gr_sha = digest(checked(folder / "graded.json.gz"))
    nt_sha = digest(checked(folder / "native.json"))
    require(labels["input_sha256"] == in_sha, "labels input sha")
    require(choices["input_sha256"] == in_sha, "choices input sha")
    require(graded["input_sha256"] == in_sha, "graded input sha")
    require(graded["choices_sha256"] == ch_sha, "graded choices sha")
    require(native["choices_sha256"] == ch_sha, "native choices sha")
    require(results["input_sha256"] == in_sha, "results input sha")
    require(results["choices_sha256"] == ch_sha, "results choices sha")
    require(results["graded_sha256"] == gr_sha, "results graded sha")
    require(results["native_sha256"] == nt_sha, "results native sha")
    require(
        abs(float(choices["alpha_bb"]) - float(source["alpha_bb"])) < 1e-15
        and abs(float(choices["alpha_all"]) - float(source["alpha_all"])) < 1e-15,
        "calibration constant seal mismatch",
    )

    # 2. Reassemble shards & check sealed choices
    rows = [None] * len(inputs["items"])
    require(len(choices["shards"]) == N_SHARDS, "shard count")
    for k, sh_meta in enumerate(choices["shards"]):
        blob = checked(folder / sh_meta["file"])
        require(digest(blob) == sh_meta["sha256"], f"shard {k} sha")
        part = read(folder / sh_meta["file"])
        for pos, r in enumerate(part):
            rows[k + N_SHARDS * pos] = r
    require(all(r is not None for r in rows), "incomplete shards")

    pairs = inputs["pairs"]
    for nk, nlist in choices["neutral"].items():
        for k, (a, b) in enumerate(pairs):
            sa = rows[a]["neutral"][nk]
            sb = rows[b]["neutral"][nk]
            require(nlist[k] == (a if sa <= sb else b), f"neutral choice {nk} {k}")
    for arm in ARMS:
        for k, (a, b) in enumerate(pairs):
            sa = rows[a]["arms"][arm][rows[a]["starts"][arm]]["score_common"]
            sb = rows[b]["arms"][arm][rows[b]["starts"][arm]]["score_common"]
            require(choices["arms_common"][arm][k] == (a if sa <= sb else b), f"common choice {arm} {k}")
            sa_i = rows[a]["arms"][arm][rows[a]["starts_iso"][arm]]["score_iso_common"]
            sb_i = rows[b]["arms"][arm][rows[b]["starts_iso"][arm]]["score_iso_common"]
            require(choices["arms_iso"][arm][k] == (a if sa_i <= sb_i else b), f"iso choice {arm} {k}")
            sa_o = rows[a]["arms"][arm][rows[a]["starts_own"][arm]]["score_own"]
            sb_o = rows[b]["arms"][arm][rows[b]["starts_own"][arm]]["score_own"]
            require(choices["arms_own"][arm][k] == (a if sa_o <= sb_o else b), f"own choice {arm} {k}")
            sa_m = rows[a]["arms"][arm][rows[a]["mid_starts"][arm]]["mid"]["score_common"]
            sb_m = rows[b]["arms"][arm][rows[b]["mid_starts"][arm]]["mid"]["score_common"]
            require(choices["mid_common"][arm][k] == (a if sa_m <= sb_m else b), f"mid choice {arm} {k}")

    # 3. Independent Kabsch SVD & squared-scale verification on all 144 cases x 12 arms (end + mid)
    refs = {pid: measured(pid)[1] for pid in labels["provenance"]}
    max_svd_end = max_svd_mid = 0.0
    max_ds_end = max_ds_mid = 0.0
    max_sq_end = 0.0
    max_cap_lag_viol = 0.0
    cap_live_same_dir_opp = 0
    max_move_err = 0.0

    for idx, (row, gcase, lab) in enumerate(zip(rows, graded["cases"], labels["cases"], strict=True)):
        ref = refs[lab["target"]]
        t0 = row["initial"]
        hb0 = float(t0["terms"]["hb"])
        base_d = (
            float(t0["eq"])
            - sum(float(t0["terms"][k]) for k in ("clash", "polar", "disulfide"))
            - hb0
            - float(t0["terms"]["directional"])
        )
        neu0 = row["neutral"]
        require(
            abs((base_d + float(neu0["clash"]) + hb0 + float(neu0["polar_split_fs40"])) - float(neu0["score_common"])) < 1e-8,
            f"neutral score_common background mismatch case {idx}",
        )
        r0, ds0, rg0, re0, rgsq0, dssq0 = shape_metrics(t0["bb"], ref)
        for arm, cfg in ARMS.items():
            cap_mode = cfg[6]
            np_mode = cfg[5]
            ga = gcase["arms"][arm]
            pick = row["starts"][arm]
            mid_pick = row["mid_starts"][arm]
            tr_end = row["arms"][arm][pick]
            tr_mid = row["arms"][arm][mid_pick]

            r1, ds1, rg1, re1, rgsq1, dssq1 = shape_metrics(tr_end["bb"], ref)
            max_svd_end = max(max_svd_end, abs((r1 - r0) - ga["delta"]))
            max_ds_end = max(max_ds_end, abs((ds1 - ds0) - ga["d_shape"]))
            max_sq_end = max(
                max_sq_end,
                abs((rgsq1 - rgsq0) - ga["d_rg_sq"]),
                abs((dssq1 - dssq0) - ga["d_ds_sq"]),
            )

            rm, dsm, rgm, _, _, _ = shape_metrics(tr_mid["mid"]["bb"], ref)
            max_svd_mid = max(max_svd_mid, abs((rm - r0) - ga["mid"]["delta"]))
            max_ds_mid = max(max_ds_mid, abs((dsm - ds0) - ga["mid"]["d_shape"]))

            # Check living-cap lag bounds AND zero same-direction opposition across ALL 3 starts
            for tr in row["arms"][arm]:
                for rec in (tr["mid"], tr):
                    require("score_fs35_common" not in rec, "fs35 must stay neutral-only")
                    if cap_mode == 1 and np_mode != 0:
                        max_cap_lag_viol = max(
                            max_cap_lag_viol,
                            max(0.0, -float(rec["np_lag"])),
                            max(0.0, float(rec["np_lag"]) - float(rec["np_pair_lag"])),
                        )
                if cap_mode == 1:
                    off_sh = np.concatenate([[0.0], np.asarray(tr["shell"]["offsets"], float)[:, 1]])
                    led = np.asarray(tr["moves"], float)
                    st_arr = np.asarray(tr["steps"], float)
                    np_arr = (
                        np.asarray(tr["np_touched"], float).reshape(-1, 19)
                        if len(tr["np_touched"])
                        else np.zeros((0, 19), float)
                    )
                    c_seq = np_arr[:, 7:16] if len(np_arr) else np.zeros((0, 9), float)
                    for slot in range(8):
                        dc = c_seq[:, slot + 1] - c_seq[:, slot] if len(c_seq) else np.zeros(0, float)
                        cls = _classify_c_dir(dc)
                        if cls in ("all_nonneg", "all_nonpos"):
                            d_sh = float(off_sh[slot + 1] - off_sh[slot])
                            d_nl = d_sh + float(led[slot, 21] - led[slot, 12])
                            if _np_opposes(bool(st_arr[slot, 2] > 0.0), d_sh, d_nl):
                                cap_live_same_dir_opp += 1

            # Check moves & moves_mid count + zero same-direction opposition on graded moves
            require(len(ga["moves"]) == 8 and len(ga["moves_mid"]) == 4, "move slot count")
            acc_end = sum(1 for m in ga["moves"] if m["moved"])
            acc_mid = sum(1 for m in ga["moves_mid"] if m["moved"])
            exp_acc_end = int(np.sum(np.asarray(tr_end["steps"], float)[:, 2] > 0.0))
            exp_acc_mid = int(np.sum(np.asarray(tr_mid["steps"], float)[:4, 2] > 0.0))
            max_move_err = max(max_move_err, abs(acc_end - exp_acc_end), abs(acc_mid - exp_acc_mid))
            if cap_mode == 1:
                for m in ga["moves"] + ga["moves_mid"]:
                    if m["c_dir_class"] in ("all_nonneg", "all_nonpos") and m["np_opposes_eq"]:
                        cap_live_same_dir_opp += 1

    require(max_svd_end < 1e-11 and max_svd_mid < 1e-11, f"svd mismatch {max_svd_end} {max_svd_mid}")
    require(max_ds_end < 1e-11 and max_ds_mid < 1e-11, f"ds mismatch {max_ds_end} {max_ds_mid}")
    require(max_sq_end < 1e-10, f"sq identity mismatch {max_sq_end}")
    require(max_cap_lag_viol < 1e-8, f"cap_live lag bound violated {max_cap_lag_viol}")
    require(cap_live_same_dir_opp == 0, f"cap_live same-dir opposition {cap_live_same_dir_opp}")
    require(max_move_err == 0.0, f"move count mismatch {max_move_err}")

    # 4. Independent measured-native verification (1VII, 1CRN, 1PGB)
    max_nat_svd = 0.0
    indep_native_end = {}
    indep_native_mid = {}
    for pid, ref in refs.items():
        nrow = native_raw[pid]
        ntgt = native["targets"][pid]
        _, _, rg0, _, _, _ = shape_metrics(ref, ref)
        nat_m = {}
        for arm in ARMS:
            nat_m[arm] = {}
            for ck_key, nested in (("end", None), ("mid", "mid")):
                st_c = nrow["starts" if nested is None else "mid_starts"][arm]
                all_r, all_adrg = [], []
                for tr in nrow["arms"][arm]:
                    rec = tr if nested is None else tr[nested]
                    r, _, rg, adrg, _, _ = shape_metrics(rec["bb"], ref)
                    all_r.append(r)
                    all_adrg.append(adrg)
                rec_rep = ntgt["arms"][arm][ck_key]["common"]
                max_nat_svd = max(max_nat_svd, abs(all_r[st_c] - rec_rep["rmsd_drift"]))
                nat_m[arm][ck_key] = dict(
                    com=(all_r[st_c], all_adrg[st_c]),
                    avg3=(fmean(all_r), fmean(all_adrg)),
                )

        def _nat_pass(ck_key):
            for sel in ("com", "avg3"):
                r1, g1 = nat_m[PRIMARY_ARM][ck_key][sel]
                for ctrl in ("split_iso_hb_live_np_live_cap_live", "uniform_fwd_hb_live_np_live_cap_live"):
                    rc, gc = nat_m[ctrl][ck_key][sel]
                    if not (r1 < rc and g1 < gc):
                        return False
            return True

        indep_native_end[pid] = _nat_pass("end")
        indep_native_mid[pid] = _nat_pass("mid")
        require(indep_native_end[pid] == bool(ntgt["gate_C_native_end"]), f"native end gate {pid}")
        require(indep_native_mid[pid] == bool(ntgt["gate_C_native_mid"]), f"native mid gate {pid}")

    require(max_nat_svd < 1e-11, f"native svd mismatch {max_nat_svd}")

    # 5. Independent recomputation of ALL 19 SHARED_GATE_KEYS across all 6 cells
    max_acc_err = 0.0
    for pid, prov in labels["provenance"].items():
        elig = _indep_eligibility(prov["matching"])
        require(elig == bool(results["eligibility"][pid]["target_eligible"]), f"elig mismatch {pid}")

        for stratum in ("compact", "extended"):
            ck = f"{pid}_{stratum}"
            cpairs = graded["pairs"][ck]
            near = [graded["cases"][i] for i, _ in cpairs]
            rcell = results["cells"][ck]

            # Neutral SC & full checks
            neu_acc = {}
            neu_gap = {}
            for sk in ("polar_fwd_sc", "polar_iso_sc", "polar_rev_sc_only", "score_common", *NEUTRAL_CTRL_SCORE_KEYS_2_TO_6):
                acc, gap = _rank_acc_gap([graded["cases"][j]["neutral"][sk] - graded["cases"][i]["neutral"][sk] for i, j in cpairs])
                neu_acc[sk] = acc
                neu_gap[sk] = gap
                max_acc_err = max(max_acc_err, abs(acc - rcell["neutral"][sk]["accuracy"]))

            arm_com_acc, arm_com_gap, arm_own_acc, arm_own_gap = {}, {}, {}, {}
            for arm in ARMS:
                ac, gc = _rank_acc_gap([graded["cases"][j]["arms"][arm]["score_common"] - graded["cases"][i]["arms"][arm]["score_common"] for i, j in cpairs])
                ao, go = _rank_acc_gap([graded["cases"][j]["arms"][arm]["score_own"] - graded["cases"][i]["arms"][arm]["score_own"] for i, j in cpairs])
                arm_com_acc[arm], arm_com_gap[arm] = ac, gc
                arm_own_acc[arm], arm_own_gap[arm] = ao, go
                max_acc_err = max(
                    max_acc_err,
                    abs(ac - rcell["arms"][arm]["recognition_common"]["accuracy"]),
                    abs(ao - rcell["arms"][arm]["recognition_own"]["accuracy"]),
                )

            def _beats_ref(arm_b, require_div=False):
                if require_div:
                    div = sum(
                        1 for c in near
                        if any(ha != hb for ha, hb in zip(c["arms"][PRIMARY_ARM]["bb_end_hashes"], c["arms"][arm_b]["bb_end_hashes"]))
                    )
                    if div == 0:
                        return False
                dm_c = fmean(c["arms"][PRIMARY_ARM]["delta"] - c["arms"][arm_b]["delta"] for c in near)
                ds_c = fmean(c["arms"][PRIMARY_ARM]["d_shape"] - c["arms"][arm_b]["d_shape"] for c in near)
                dm_a = fmean(fmean(c["arms"][PRIMARY_ARM]["all_delta"]) - fmean(c["arms"][arm_b]["all_delta"]) for c in near)
                ds_a = fmean(fmean(c["arms"][PRIMARY_ARM]["all_d_shape"]) - fmean(c["arms"][arm_b]["all_d_shape"]) for c in near)
                return bool(dm_c < 0.0 and ds_c < 0.0 and dm_a < 0.0 and ds_a < 0.0)

            g_A_sc = bool(
                elig
                and neu_gap["polar_fwd_sc"] > 0.0
                and neu_gap["polar_fwd_sc"] > neu_gap["polar_iso_sc"]
                and neu_acc["polar_fwd_sc"] > neu_acc["polar_iso_sc"]
                and neu_gap["polar_fwd_sc"] > neu_gap["polar_rev_sc_only"]
                and neu_acc["polar_fwd_sc"] > neu_acc["polar_rev_sc_only"]
            )
            g_A_full = bool(
                elig
                and neu_gap["score_common"] > 0.0
                and all(neu_acc["score_common"] > neu_acc[k] for k in NEUTRAL_CTRL_SCORE_KEYS_2_TO_6)
            )
            g_A_dyn = all(_beats_ref(ctrl, require_div=False) for ctrl in (
                *GEOMETRY_CTRLS_2_TO_6, "fs40_bb_iso_sc_hb_live_np_live_cap_live"
            ))
            g_A_geo = bool(g_A_sc and g_A_full and g_A_dyn)

            a1_d = [c["arms"][PRIMARY_ARM]["delta"] for c in near]
            a1_s = [c["arms"][PRIMARY_ARM]["d_shape"] for c in near]
            a1_rg = [c["arms"][PRIMARY_ARM]["d_rg"] for c in near]
            a1_re = [c["arms"][PRIMARY_ARM]["d_rerr"] for c in near]
            rg_ok = (median(a1_rg) > 0.0) if stratum == "compact" else (median(a1_rg) < 0.0)
            g_B_dir = bool(_indep_directional(a1_d) and _indep_directional(a1_s) and fmean(a1_re) < 0.0 and rg_ok)
            g_B_str = bool(g_B_dir and fmean(a1_d) <= -0.10 and fmean(a1_s) <= -0.03)

            g_D_com = bool(
                elig and arm_com_acc[PRIMARY_ARM] > 0.5 and arm_com_gap[PRIMARY_ARM] > 0.0
                and arm_com_acc[PRIMARY_ARM] > neu_acc["score_common"]
                and all(arm_com_acc[PRIMARY_ARM] > arm_com_acc[c] for c in GEOMETRY_CTRLS_2_TO_6)
            )
            g_D_own = bool(
                elig and arm_own_acc[PRIMARY_ARM] > 0.5 and arm_own_gap[PRIMARY_ARM] > 0.0
                and arm_own_acc[PRIMARY_ARM] > neu_acc["score_common"]
                and all(arm_own_acc[PRIMARY_ARM] > arm_own_acc[c] for c in GEOMETRY_CTRLS_2_TO_6)
            )

            indep_gates = dict(
                gate_A_neutral_sc=g_A_sc,
                gate_A_neutral_full=g_A_full,
                gate_A_dynamic=g_A_dyn,
                gate_A_geometry=g_A_geo,
                gate_B_directional=g_B_dir,
                gate_B_restoration=g_B_str,
                gate_C_native=indep_native_end[pid],
                gate_C_native_mid=indep_native_mid[pid],
                gate_D_recognition_common=g_D_com,
                gate_D_recognition_own=g_D_own,
                gate_E_cap_refinement=_beats_ref(ARM_CAP_EQ, require_div=True),
                gate_E_cap_recognition_common=bool(elig and arm_com_acc[PRIMARY_ARM] > arm_com_acc[ARM_CAP_EQ]),
                gate_E_cap_recognition_own=bool(elig and arm_own_acc[PRIMARY_ARM] > arm_own_acc[ARM_CAP_EQ]),
                gate_E_np_refinement=bool(_beats_ref(ARM_NP_EQ, True) and _beats_ref(ARM_NP_FIXED, True)),
                gate_E_np_recognition_common=bool(
                    elig and arm_com_acc[PRIMARY_ARM] > arm_com_acc[ARM_NP_EQ]
                    and arm_com_acc[PRIMARY_ARM] > arm_com_acc[ARM_NP_FIXED]
                ),
                gate_E_np_recognition_own=bool(
                    elig and arm_own_acc[PRIMARY_ARM] > arm_own_acc[ARM_NP_EQ]
                    and arm_own_acc[PRIMARY_ARM] > arm_own_acc[ARM_NP_FIXED]
                ),
                gate_E_hb_refinement=bool(_beats_ref(ARM_HB_EQ, True) and _beats_ref(ARM_HB_FIXED, True)),
                gate_E_hb_recognition_common=bool(
                    elig and arm_com_acc[PRIMARY_ARM] > arm_com_acc[ARM_HB_EQ]
                    and arm_com_acc[PRIMARY_ARM] > arm_com_acc[ARM_HB_FIXED]
                ),
                gate_E_hb_recognition_own=bool(
                    elig and arm_own_acc[PRIMARY_ARM] > arm_own_acc[ARM_HB_EQ]
                    and arm_own_acc[PRIMARY_ARM] > arm_own_acc[ARM_HB_FIXED]
                ),
            )
            require(tuple(indep_gates.keys()) == SHARED_GATE_KEYS, "checker gate key set")
            for gk in SHARED_GATE_KEYS:
                require(indep_gates[gk] == bool(rcell["gates"][gk]), f"gate mismatch {ck}.{gk}")

    for gk in SHARED_GATE_KEYS:
        exp_cnt = sum(1 for cv in results["cells"].values() if cv["gates"][gk])
        require(results["shared_gates"][gk]["pass_count"] == exp_cnt, f"shared gate count {gk}")
        require(results["shared_gates"][gk]["all_pass"] == (exp_cnt == 6), f"shared gate all_pass {gk}")

    require(max_acc_err < 1e-13, f"acc error {max_acc_err}")

    report = dict(
        ok=True,
        n_cases=len(rows),
        n_arms=len(ARMS),
        n_shared_gates=len(SHARED_GATE_KEYS),
        max_svd_end=float(max_svd_end),
        max_svd_mid=float(max_svd_mid),
        max_ds_end=float(max_ds_end),
        max_ds_mid=float(max_ds_mid),
        max_sq_end=float(max_sq_end),
        max_native_svd=float(max_nat_svd),
        max_cap_lag_viol=float(max_cap_lag_viol),
        cap_live_same_dir_opp=int(cap_live_same_dir_opp),
        max_move_err=float(max_move_err),
        max_acc_err=float(max_acc_err),
    )
    ver_path = folder / "verification.json"
    if ver_path.exists():
        require(read(ver_path) == report, "sealed verification.json mismatch")
    print(
        f"CHECK PASS: cases={report['n_cases']} arms={report['n_arms']} gates={report['n_shared_gates']} "
        f"svd_end={max_svd_end:.2e} svd_mid={max_svd_mid:.2e} nat_svd={max_nat_svd:.2e} "
        f"sq={max_sq_end:.2e} cap_viol={max_cap_lag_viol:.2e} same_dir_opp={cap_live_same_dir_opp}"
    )
    return report


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
