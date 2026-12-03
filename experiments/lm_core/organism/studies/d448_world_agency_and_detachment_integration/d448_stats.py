"""
Stage S12 (`d448_world_agency_and_detachment_integration`) Pure-Stdlib+NumPy Exact Statistical
Engine, Pure-Physics AST & `sys.setprofile` Auditor, and Algebraic Unit-Check Verifier (`d448_stats.py`).

ZERO `scipy`, ZERO ML/autograd libraries, ZERO `pickle`, ZERO bare `assert`s.
"""
from __future__ import annotations

import ast
import hashlib
import inspect
import json
import math
import os
from pathlib import Path
import subprocess
import sys
from typing import Any, Sequence

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

import numpy as np  # noqa: E402

from d448_body import (  # noqa: E402
    S3WorldCore,
    _require,
    build_abelian_z6_so12,
    build_s3_regular_so12,
    integrate_lohe_rk4,
    s3_mul,
    settle_three_osc_lohe_rk4,
    settle_two_osc_lohe_rk4,
    three_osc_amp_quat_exact,
    two_osc_amp_quat_exact,
)

_PKG_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _PKG_DIR.parents[4]

FORBIDDEN_IMPORTS: frozenset[str] = frozenset({
    "scipy", "torch", "jax", "tensorflow", "sklearn", "keras", "transformers",
    "datasets", "pyarrow", "heapq", "networkx", "igraph", "pickle", "_pickle",
    "dill", "marshal", "shelve", "mlx", "autograd", "optax", "flax", "chainer",
    "mxnet", "paddle", "cupy", "lightgbm", "xgboost", "catboost", "theano",
    "cntk", "nltk", "spacy",
})

BODY_FORBIDDEN_SYMBOLS: frozenset[str] = frozenset({
    "argmax", "argmin", "argsort", "argpartition", "partition", "sorted", "sort",
    "svd", "eigh", "eig", "qr", "cholesky", "pinv", "lstsq", "solve", "det",
    "eigvals", "eigvalsh", "slogdet",
})

# Exact two-sided Student-t 97.5th percentile table for df = 1..30 (exact to 10+ digits).
_STUDENT_T_975: dict[int, float] = {
    1: 12.7062047364, 2: 4.3026527299, 3: 3.1824463053, 4: 2.7764451052,
    5: 2.5705818366, 6: 2.4469118488, 7: 2.3646242510, 8: 2.3060041350,
    9: 2.2621571627, 10: 2.2281388520, 11: 2.2009851601, 12: 2.1788128297,
    13: 2.1603686565, 14: 2.1447866879, 15: 2.1314495456, 16: 2.1199052992,
    17: 2.1098155778, 18: 2.1009220402, 19: 2.0930240544, 20: 2.0859634473,
    21: 2.0796138447, 22: 2.0738730679, 23: 2.0686576104, 24: 2.0638985616,
    25: 2.0595385528, 26: 2.0555294386, 27: 2.0518305165, 28: 2.0484071418,
    29: 2.0452296421, 30: 2.0422724563,
}


def file_sha256(fpath: Path) -> str:
    h = hashlib.sha256()
    with fpath.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def exact_student_t_975(df: int) -> float:
    d = int(df)
    _require(d >= 1, f"df must be >= 1, got {d}")
    if d in _STUDENT_T_975:
        return float(_STUDENT_T_975[d])
    z = 1.959963984540054
    z3 = z * z * z
    z5 = z3 * z * z
    return float(z + (z3 + z) / (4.0 * d) + (5.0 * z5 + 16.0 * z3 + 3.0 * z) / (96.0 * d * d))


def exact_wilcoxon_signed_rank_detail(diffs: np.ndarray) -> dict[str, Any]:
    """Exact two-sided `2^m` DP Wilcoxon signed-rank test (round 12, zeros dropped, ZERO scipy!)."""
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return {"n_nz": 0, "num": 1, "den": 1, "p": 1.0}
    abs_nz = np.abs(np.round(nz, 12))
    order = np.argsort(abs_nz)
    ranks = np.empty(m, dtype=np.float64)
    i = 0
    while i < m:
        j = i
        while j + 1 < m and abs(abs_nz[order[j + 1]] - abs_nz[order[i]]) <= 1e-12:
            j += 1
        avg_rank = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg_rank
        i = j + 1

    r2 = [int(round(2.0 * float(r))) for r in ranks]
    s_tot = sum(r2)
    w_obs2 = sum(r2[idx] for idx in range(m) if nz[idx] > 0.0)
    dist_obs2 = abs(2 * w_obs2 - s_tot)

    dp = [0] * (s_tot + 1)
    dp[0] = 1
    cur_max = 0
    for w in r2:
        cur_max += w
        for s in range(cur_max, w - 1, -1):
            dp[s] += dp[s - w]

    extreme = 0
    for s, cnt in enumerate(dp):
        if cnt and abs(2 * s - s_tot) >= dist_obs2:
            extreme += cnt
    den = 1 << m
    return {"n_nz": int(m), "num": int(extreme), "den": int(den), "p": float(extreme) / float(den)}


def dp_wilcoxon_unit_check() -> dict[str, Any]:
    """Verify exact DP Wilcoxon matches brute-force enumeration over 2^9 sign assignments with ties."""
    sample = np.array([0.0, 1.0, 1.0, -2.0, 3.0, 4.0, 5.0, -5.0, 6.0, 7.0], dtype=np.float64)
    d = exact_wilcoxon_signed_rank_detail(sample)
    nz = np.array([1.0, 1.0, -2.0, 3.0, 4.0, 5.0, -5.0, 6.0, 7.0], dtype=np.float64)
    ranks = np.array([1.5, 1.5, 3.0, 4.0, 5.0, 6.5, 6.5, 8.0, 9.0], dtype=np.float64)
    s_tot = float(np.sum(ranks))
    w_obs = float(np.sum(ranks[nz > 0]))
    dist_obs = abs(2.0 * w_obs - s_tot) - 1e-12
    bf_extreme = 0
    for mask in range(1 << len(nz)):
        w_cur = sum(ranks[b] for b in range(len(nz)) if (mask >> b) & 1)
        if abs(2.0 * w_cur - s_tot) >= dist_obs:
            bf_extreme += 1
    ok = bool(
        d["n_nz"] == 9
        and d["num"] == bf_extreme
        and d["den"] == 512
        and abs(d["p"] - bf_extreme / 512.0) <= 1e-15
    )
    _require(ok, f"DP Wilcoxon unit check failed: dp={d}, bf={bf_extreme}")
    return {"verified": ok, **d}


def summarize_paired_diffs(diffs: Sequence[float], expected_direction: str = "positive") -> dict[str, Any]:
    arr = np.asarray(diffs, dtype=np.float64)
    n = int(len(arr))
    _require(n >= 2, f"Need >= 2 paired diffs, got {n}")
    mean_d = float(np.mean(arr))
    med_d = float(np.median(arr))
    sd_d = float(np.std(arr, ddof=1))
    se_d = sd_d / math.sqrt(float(n))
    t_crit = exact_student_t_975(n - 1)
    ci_lo = mean_d - t_crit * se_d
    ci_hi = mean_d + t_crit * se_d
    if expected_direction == "positive":
        wins = int(np.sum(arr > 1e-12))
        losses = int(np.sum(arr < -1e-12))
        dir_ok = bool(mean_d > 0.0)
    else:
        wins = int(np.sum(arr < -1e-12))
        losses = int(np.sum(arr > 1e-12))
        dir_ok = bool(mean_d < 0.0)
    ties = n - wins - losses
    w_det = exact_wilcoxon_signed_rank_detail(arr)
    return {
        "n": n,
        "expected_direction": str(expected_direction),
        "direction_matched": dir_ok,
        "mean_diff": round(mean_d, 6),
        "median_diff": round(med_d, 6),
        "sd_diff_ddof1": round(sd_d, 6),
        "student_t_ci95_low": round(ci_lo, 6),
        "student_t_ci95_high": round(ci_hi, 6),
        "wins": wins,
        "ties": ties,
        "losses": losses,
        "exact_wilcoxon_p_exact": float(w_det["p"]),
        "exact_wilcoxon_num": int(w_det["num"]),
        "exact_wilcoxon_den": int(w_det["den"]),
    }


def holm_bonferroni(p_map: dict[str, float], alpha: float = 0.05) -> dict[str, dict[str, Any]]:
    items = sorted(p_map.items(), key=lambda kv: (float(kv[1]), kv[0]))
    m = len(items)
    out: dict[str, dict[str, Any]] = {}
    running_max = 0.0
    for rank, (k, p_raw) in enumerate(items):
        adj = min(1.0, float(p_raw) * float(m - rank))
        if adj > running_max:
            running_max = adj
        out[k] = {
            "raw_p": float(p_raw),
            "holm_adj_p": float(running_max),
            "rank": int(rank + 1),
            "significant_at_0_05": bool(running_max < float(alpha)),
        }
    return out


def benjamini_hochberg_directional(
    p_map: dict[str, float],
    dir_map: dict[str, bool],
    q: float = 0.05,
) -> dict[str, dict[str, Any]]:
    items = sorted(p_map.items(), key=lambda kv: (float(kv[1]), kv[0]))
    m = len(items)
    raw_q = [min(1.0, float(p) * float(m) / float(rank + 1)) for rank, (_, p) in enumerate(items)]
    adj_q = list(raw_q)
    for i in range(m - 2, -1, -1):
        if adj_q[i] > adj_q[i + 1]:
            adj_q[i] = adj_q[i + 1]
    out: dict[str, dict[str, Any]] = {}
    for rank, (k, p_raw) in enumerate(items):
        q_val = float(adj_q[rank])
        sig = bool(q_val < float(q))
        d_ok = bool(dir_map[k])
        if sig and d_ok:
            status = "CONFIRMED"
        elif sig and (not d_ok):
            status = "REVERSAL"
        else:
            status = "UNCONFIRMED"
        out[k] = {
            "raw_p": float(p_raw),
            "bh_q": q_val,
            "direction_matched": d_ok,
            "confirmed_directional": bool(sig and d_ok),
            "significant_reversal": bool(sig and (not d_ok)),
            "status": status,
        }
    return out


# =============================================================================
# Algebraic, AST Purity, Seed Disjointness, & Runtime `sys.setprofile` Audits
# =============================================================================

def verify_rk4_lohe_and_group_unit_checks(phi_z6: tuple[int, ...] = (0, 1, 3, 5, 2, 4)) -> dict[str, Any]:
    """Deterministic analytic identities for RK4 `loheRHS` and `S_3` vs `Z_6` `SO(12)` groups."""
    # 1. RK4 vs analytic twoOscAmpQuat & threeOscAmpQuat + sphere conservation + energy dissipation
    dt, steps = 0.02, 100
    tau = dt * steps
    inv2 = 1.0 / math.sqrt(2.0)
    inv3 = 1.0 / math.sqrt(3.0)
    r2 = settle_two_osc_lohe_rk4(0.85, 0.25, gain=1.0, dt=dt, n_steps=steps)
    q2_ex = two_osc_amp_quat_exact(inv2, inv2, 0.85, 0.25, tau)
    err2 = float(np.linalg.norm(r2["q"] - q2_ex))

    r3 = settle_three_osc_lohe_rk4(0.75, 0.30, 0.0, gain=1.0, dt=dt, n_steps=steps)
    q3_ex = three_osc_amp_quat_exact(inv3, inv3, inv3, 0.75, 0.30, 0.0, tau)
    err3 = float(np.linalg.norm(r3["q"] - q3_ex))

    a6 = integrate_lohe_rk4(np.full(6, 1.0 / math.sqrt(6.0)), np.array([1.2, 0.2, 0.0, -0.3, 0.5, 0.1]), dt=0.04, n_steps=80)
    norm6_err = abs(float(np.linalg.norm(a6)) - 1.0)
    dissip_ok = bool(r2["energy_final"] < r2["energy_init"] and r3["energy_final"] < r3["energy_init"])
    rk4_ok = bool(
        err2 < 1e-8
        and err3 < 1e-8
        and r2["norm_err"] < 1e-10
        and r3["norm_err"] < 1e-10
        and norm6_err < 1e-10
        and dissip_ok
    )

    # 2. Non-Abelian S_3 vs real non-identity commuting Z_6 in SO(12)
    L_s3, R_s3 = build_s3_regular_so12()
    A_z6 = build_abelian_z6_so12(phi_z6)
    s3_noncomm_frob = float(np.linalg.norm(L_s3[1] @ L_s3[2] - L_s3[2] @ L_s3[1]))
    s3_max_orth_err = max(
        float(np.linalg.norm(M.T @ M - np.eye(12)))
        for M in list(L_s3) + list(R_s3) + list(A_z6)
    )
    s3_max_det_err = max(
        abs(float(np.linalg.det(M)) - 1.0)
        for M in list(L_s3) + list(R_s3) + list(A_z6)
    )
    ab_max_comm_err = max(
        float(np.linalg.norm(A_z6[i] @ A_z6[j] - A_z6[j] @ A_z6[i]))
        for i in range(6) for j in range(6)
    )
    ab_min_nonid_dist = min(
        float(np.linalg.norm(A_z6[i] - np.eye(12)))
        for i in range(1, 6)
    )
    # Check left/right homomorphism: L[a] @ L[b] == L[a*b] and L[a] @ R[b] == R[b] @ L[a]
    hom_err = max(
        float(np.linalg.norm(L_s3[a] @ L_s3[b] - L_s3[s3_mul(a, b)]))
        for a in range(6) for b in range(6)
    )
    group_ok = bool(
        s3_noncomm_frob > 2.0
        and s3_max_orth_err < 1e-12
        and s3_max_det_err < 1e-12
        and hom_err < 1e-12
        and ab_max_comm_err < 1e-12
        and ab_min_nonid_dist > 2.0
    )

    # 3. CoreSys signature purity (ZERO LangState / Utterance parameters)
    sig_params = list(inspect.signature(S3WorldCore.step_core).parameters.keys())
    core_sig_ok = bool(sig_params == ["self", "obs_vec"])

    return {
        "rk4_check": {
            "err_2osc": err2,
            "err_3osc": err3,
            "norm6_err": norm6_err,
            "dissip_ok": dissip_ok,
            "passed": rk4_ok,
        },
        "group_check": {
            "s3_noncomm_frob": s3_noncomm_frob,
            "max_orth_err": s3_max_orth_err,
            "max_det_err": s3_max_det_err,
            "hom_err": hom_err,
            "ab_max_comm_err": ab_max_comm_err,
            "ab_min_nonid_dist": ab_min_nonid_dist,
            "passed": group_ok,
        },
        "core_sig_check": {
            "step_core_params": sig_params,
            "passed": core_sig_ok,
        },
    }


def audit_pure_physics_ast(pkg_dir: Path | None = None) -> dict[str, Any]:
    """AST + raw-text purity audit across all executed Python modules in d448."""
    root = _PKG_DIR if pkg_dir is None else pkg_dir
    py_files = sorted(root.glob("*.py"))
    violations: list[dict[str, Any]] = []
    bare_asserts: list[dict[str, Any]] = []
    body_forbidden_hits: list[dict[str, Any]] = []
    body_argmax_text_count = 0
    scanned: list[str] = []

    for fpath in py_files:
        label = f"d448/{fpath.name}"
        scanned.append(label)
        src = fpath.read_text(encoding="utf-8")
        tree = ast.parse(src)
        is_body = fpath.name == "d448_body.py"
        if is_body:
            body_argmax_text_count = src.lower().count("argmax")
        assert_lines: list[int] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Assert):
                assert_lines.append(int(node.lineno))
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.lower().split(".")[0]
                    if top in FORBIDDEN_IMPORTS:
                        violations.append({"file": label, "line": int(node.lineno), "name": alias.name})
            elif isinstance(node, ast.ImportFrom):
                mod = (node.module or "").lower()
                top = mod.split(".")[0] if mod else ""
                if top in FORBIDDEN_IMPORTS:
                    violations.append({"file": label, "line": int(node.lineno), "name": mod})
                for alias in node.names:
                    nm = alias.name.lower()
                    if nm in FORBIDDEN_IMPORTS:
                        violations.append({"file": label, "line": int(node.lineno), "name": alias.name})
                    if is_body and nm in BODY_FORBIDDEN_SYMBOLS:
                        body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": alias.name})
            elif is_body and isinstance(node, ast.FunctionDef):
                if node.name.lower() in BODY_FORBIDDEN_SYMBOLS:
                    body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": node.name})
            elif is_body and isinstance(node, ast.Name):
                if node.id.lower() in BODY_FORBIDDEN_SYMBOLS:
                    body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": node.id})
            elif is_body and isinstance(node, ast.Attribute):
                if node.attr.lower() in BODY_FORBIDDEN_SYMBOLS:
                    body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": node.attr})
            elif is_body and isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name) and node.func.id in ("max", "min"):
                    has_key_kw = any(kw.arg == "key" for kw in node.keywords)
                    has_range_or_gen = any(
                        isinstance(a, ast.GeneratorExp)
                        or (isinstance(a, ast.Call) and isinstance(a.func, ast.Name) and a.func.id == "range")
                        for a in node.args
                    )
                    if has_key_kw or has_range_or_gen:
                        body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": f"disguised_{node.func.id}"})
        if assert_lines:
            bare_asserts.append({"file": label, "lines": sorted(assert_lines)})

    return {
        "files_scanned": scanned,
        "violations": violations,
        "bare_assert_files": bare_asserts,
        "d448_body_forbidden_hits": body_forbidden_hits,
        "d448_body_argmax_text_count": int(body_argmax_text_count),
        "clean": bool(
            len(violations) == 0
            and len(bare_asserts) == 0
            and len(body_forbidden_hits) == 0
            and body_argmax_text_count == 0
            and len(scanned) >= 6
        ),
    }


def audit_seed_disjointness(dev_seeds: Sequence[int], fresh_seeds: Sequence[int]) -> dict[str, Any]:
    """Verify strict seed disjointness between dev, fresh, and prior stages `d400..d447`."""
    dev_set = set(int(s) for s in dev_seeds)
    fresh_set = set(int(s) for s in fresh_seeds)
    overlap_dev_fresh = sorted(dev_set & fresh_set)
    prior_all: set[int] = set()
    for st in range(400, 448):
        for s in [st * 100 + k for k in (1, 2, 3, 4, 5)] + list(range(st * 100 + 11, st * 100 + 31)):
            prior_all.add(s)
    overlap_prior = sorted((dev_set | fresh_set) & prior_all)
    return {
        "dev_fresh_overlap": overlap_dev_fresh,
        "prior_d400_d447_overlap": overlap_prior,
        "clean": bool(len(overlap_dev_fresh) == 0 and len(overlap_prior) == 0),
    }


def audit_live_sys_setprofile(hp_path: Path, seed: int) -> dict[str, Any]:
    """
    Fresh-subprocess `sys.setprofile` (`call` & `c_call`) audit over a FULL single-seed run.
    Confirms ZERO `scipy`/ML/autograd/`pickle`/`_pickle` loads/calls and ZERO banned calls from `d448_body`.
    """
    code = "\n".join([
        "import json, pathlib, sys",
        "import numpy as np",
        "before_pickle = ('pickle' in sys.modules) or ('_pickle' in sys.modules)",
        "pickle_calls = []",
        "body_banned_calls = []",
        "BANNED_BODY = {'argmax','argmin','argsort','argpartition','partition','sorted','sort','svd','eigh','eig','qr','cholesky','pinv','lstsq','solve','det','eigvals','eigvalsh'}",
        "def _prof(frame, event, arg):",
        "    if event == 'call':",
        "        mod = frame.f_globals.get('__name__', '')",
        "        fn = frame.f_code.co_name",
        "        if mod in ('pickle', '_pickle') or mod.startswith('pickle.'):",
        "            pickle_calls.append(f'py:{mod}.{fn}')",
        "        if fn in BANNED_BODY:",
        "            caller = frame.f_back",
        "            if caller is not None and caller.f_globals.get('__name__', '') == 'd448_body':",
        "                body_banned_calls.append(f'py:{mod}.{fn}')",
        "    elif event == 'c_call':",
        "        mod = getattr(arg, '__module__', '') or ''",
        "        fn = getattr(arg, '__name__', str(arg))",
        "        if mod in ('pickle', '_pickle') or mod.startswith('pickle.'):",
        "            pickle_calls.append(f'c:{mod}.{fn}')",
        "        if fn in BANNED_BODY and frame.f_globals.get('__name__', '') == 'd448_body':",
        "            body_banned_calls.append(f'c:{mod}.{fn}')",
        "sys.setprofile(_prof)",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "import d448_body, d448_lang, d448_worlds",
        f"hp = json.loads(pathlib.Path({str(hp_path)!r}).read_text(encoding='utf-8'))",
        f"row = d448_worlds.evaluate_single_seed({int(seed)}, hp, d448_worlds.D448Config())",
        "sys.setprofile(None)",
        "strict_banned = {'scipy','torch','jax','tensorflow','sklearn','keras','transformers','datasets','pyarrow','mlx','autograd','optax','flax','dill','nltk','spacy'}",
        "hits = sorted([m for m in sys.modules if m.split('.')[0].lower() in strict_banned])",
        "after_pickle = ('pickle' in sys.modules) or ('_pickle' in sys.modules)",
        "pickle_imported_by_study = bool(after_pickle and (not before_pickle))",
        "print(json.dumps({'full_seed_profiled': bool(row['seed'] == " + str(int(seed)) + "), 'strict_banned_modules': hits, 'pickle_imported_by_study': pickle_imported_by_study, 'pickle_calls': pickle_calls, 'body_banned_calls': body_banned_calls}))",
    ])
    env = dict(os.environ)
    env.update({
        "PYTHONDONTWRITEBYTECODE": "1",
        "OMP_NUM_THREADS": "1",
        "OPENBLAS_NUM_THREADS": "1",
        "MKL_NUM_THREADS": "1",
        "NUMBA_NUM_THREADS": "1",
        "VECLIB_MAXIMUM_THREADS": "1",
    })
    proc = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True)
    _require(proc.returncode == 0, f"sys.setprofile subprocess failed: {proc.stderr}")
    res = json.loads(proc.stdout)
    res["clean"] = bool(
        res["full_seed_profiled"]
        and len(res["strict_banned_modules"]) == 0
        and (not res["pickle_imported_by_study"])
        and len(res["pickle_calls"]) == 0
        and len(res["body_banned_calls"]) == 0
    )
    return res


__all__ = [
    "BODY_FORBIDDEN_SYMBOLS",
    "FORBIDDEN_IMPORTS",
    "audit_live_sys_setprofile",
    "audit_pure_physics_ast",
    "audit_seed_disjointness",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "exact_student_t_975",
    "exact_wilcoxon_signed_rank_detail",
    "file_sha256",
    "holm_bonferroni",
    "summarize_paired_diffs",
    "verify_rk4_lohe_and_group_unit_checks",
]
