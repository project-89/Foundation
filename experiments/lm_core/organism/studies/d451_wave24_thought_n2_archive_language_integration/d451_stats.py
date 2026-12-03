"""
Stage S11-v2 (`d451_wave24_thought_n2_archive_language_integration`) Pure-Stdlib+NumPy
Exact Statistical Engine, Primary-x-Secondary Correlation Auditor, Pure-Physics AST &
`ast.If`/`ast.IfExp`/`np.where` Branch Auditor, Seed Disjointness Auditor (`d400..d450`),
and Live `sys.setprofile` Full-Seed Runtime Purity Auditor (`d451_stats.py`).

ZERO `scipy`, ZERO ML/autograd libraries, ZERO `pickle`, ZERO bare assertions.
"""
from __future__ import annotations

import ast
import datetime
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys
from typing import Any, Sequence

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

import numpy as np  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _PKG_DIR.parents[4]
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d451_body import require  # noqa: E402
from d451_vault import EXTERNAL_READONLY_MODULES  # noqa: E402

DEV_SEEDS: tuple[int, ...] = (45101, 45102, 45103, 45104, 45105)
FRESH_SEEDS: tuple[int, ...] = tuple(range(45111, 45131))

# Verify strict disjointness across ALL prior stages d400..d450 (51 prior stages!)
PRIOR_STAGE_SEEDS: dict[str, tuple[int, ...]] = {
    f"d{st}": tuple(
        [st * 100 + 1, st * 100 + 2, st * 100 + 3, st * 100 + 4, st * 100 + 5]
        + list(range(st * 100 + 11, st * 100 + 31))
    )
    for st in range(400, 451)
}

SEED_KEYS: frozenset[str] = frozenset({
    "seed",
    "root_seed",
    "seeds",
    "fresh_seeds",
    "dev_seeds",
    "archived_v2_seeds",
    "archived_v3_seeds",
})

FORBIDDEN_IMPORTS: frozenset[str] = frozenset({
    "scipy", "torch", "jax", "tensorflow", "sklearn", "keras", "transformers",
    "datasets", "pyarrow", "heapq", "networkx", "igraph", "pickle", "_pickle",
    "dill", "marshal", "shelve", "mlx", "autograd", "optax", "flax", "chainer",
    "mxnet", "paddle", "cupy", "lightgbm", "xgboost", "catboost", "theano",
    "cntk", "nltk", "spacy",
})

FORBIDDEN_IDENTIFIERS: frozenset[str] = frozenset({
    "deque", "csgraph", "shortest_path", "dijkstra", "astar", "a_star",
    "floyd_warshall", "bellman_ford", "heappush", "heappop", "bfs", "dfs",
    "priorityqueue",
})

BODY_FORBIDDEN_AST_SYMBOLS: frozenset[str] = frozenset({
    "argmax", "argmin", "argsort", "argpartition", "partition", "sorted", "sort",
    "svd", "eigh", "eig", "eigvals", "eigvalsh", "qr", "cholesky", "pinv",
    "lstsq", "solve", "det", "inv", "linalg", "slogdet",
    "insertion_sort", "best_k", "best_idx", "best_i", "best_s", "best_gap",
})

ARM_REGIME_BRANCH_KEYWORDS: frozenset[str] = frozenset({
    "arm", "arms", "regime", "regimes", "comparator", "ablation", "baseline",
    "null_arm", "arm_name", "regime_name",
})

_SKIP_DIRS: frozenset[str] = frozenset({
    ".git", "node_modules", ".venv", "venv", "__pycache__",
    ".numba_cache", "dist", "build", ".lake",
})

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


# =============================================================================
# Exact Statistical Engine (ZERO scipy!)
# =============================================================================
def exact_student_t_975(df: int) -> float:
    d = int(df)
    require(d >= 1, f"df must be >= 1, got {d}")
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
    require(ok, f"DP Wilcoxon unit check failed: dp={d}, bf={bf_extreme}")
    return {"verified": ok, **d}


def summarize_paired_diffs(diffs: Sequence[float], expected_direction: str = "positive") -> dict[str, Any]:
    arr = np.asarray(diffs, dtype=np.float64)
    n = int(len(arr))
    require(n >= 2, f"Need >= 2 paired diffs, got {n}")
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


def pearson_r_safe(x: np.ndarray, y: np.ndarray) -> float:
    ax = np.asarray(x, dtype=np.float64).ravel()
    ay = np.asarray(y, dtype=np.float64).ravel()
    dx = ax - float(np.mean(ax))
    dy = ay - float(np.mean(ay))
    nx = math.sqrt(float(np.dot(dx, dx)))
    ny = math.sqrt(float(np.dot(dy, dy)))
    if nx <= 1e-15 or ny <= 1e-15:
        return 0.0
    return float(np.dot(dx, dy) / (nx * ny))


def audit_contrast_nonredundancy(
    primary_vecs: dict[str, np.ndarray],
    secondary_vecs: dict[str, np.ndarray],
    r_threshold: float = 0.80,
) -> dict[str, Any]:
    """
    Verify ZERO duplicate difference vectors (including rescaled copies!) AND strict
    `max |r| < r_threshold` across ALL Primary x Secondary contrast pairs!
    """
    all_vecs = {**primary_vecs, **secondary_vecs}
    all_names = list(all_vecs.keys())
    dups: list[tuple[str, str, float]] = []
    min_pair_diff = 1e9
    for i in range(len(all_names)):
        for j in range(i + 1, len(all_names)):
            max_diff = float(np.max(np.abs(all_vecs[all_names[i]] - all_vecs[all_names[j]])))
            if max_diff < min_pair_diff:
                min_pair_diff = max_diff
            if max_diff <= 1e-9:
                dups.append((all_names[i], all_names[j], max_diff))

    ps_matrix: dict[str, dict[str, float]] = {}
    max_abs_ps_r = 0.0
    worst_pair = ("", "")
    for pn, pv in primary_vecs.items():
        ps_matrix[pn] = {}
        for sn, sv in secondary_vecs.items():
            r_val = pearson_r_safe(pv, sv)
            ps_matrix[pn][sn] = round(r_val, 6)
            if abs(r_val) > max_abs_ps_r:
                max_abs_ps_r = abs(r_val)
                worst_pair = (pn, sn)

    return {
        "n_duplicates": len(dups),
        "duplicates": dups,
        "min_pair_max_abs_diff": float(min_pair_diff),
        "max_abs_primary_secondary_r": round(float(max_abs_ps_r), 6),
        "worst_primary_secondary_pair": list(worst_pair),
        "r_threshold": float(r_threshold),
        "primary_x_secondary_r": ps_matrix,
        "zero_duplicates": len(dups) == 0,
        "low_correlation_ok": bool(max_abs_ps_r < float(r_threshold)),
        "ok": bool(len(dups) == 0 and max_abs_ps_r < float(r_threshold)),
    }


# =============================================================================
# AST Purity, `ast.If`/`ast.IfExp`/`np.where` Branch Audit, Seed Disjointness, & `sys.setprofile`
# =============================================================================
def _all_executed_python_files() -> list[tuple[str, Path]]:
    files: list[tuple[str, Path]] = []
    for fpath in sorted(_PKG_DIR.rglob("*.py")):
        files.append((f"d451/{fpath.relative_to(_PKG_DIR)}", fpath))
    for ext_label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        files.append((f"ext/{ext_label}", ext_path))
    return files


def _node_mentions_arm_or_regime(node: ast.AST) -> list[str]:
    hits: list[str] = []
    for sub in ast.walk(node):
        if isinstance(sub, ast.Name):
            lid = sub.id.lower()
            if lid in ARM_REGIME_BRANCH_KEYWORDS or lid.startswith("arm_") or lid.startswith("regime_"):
                hits.append(sub.id)
        elif isinstance(sub, ast.Attribute):
            lat = sub.attr.lower()
            if lat in ARM_REGIME_BRANCH_KEYWORDS or lat.startswith("arm_") or lat.startswith("regime_"):
                hits.append(sub.attr)
    return hits


def audit_pure_physics_ast() -> dict[str, Any]:
    violations: list[dict[str, Any]] = []
    bare_asserts: list[dict[str, Any]] = []
    body_forbidden_hits: list[dict[str, Any]] = []
    body_arm_regime_branch_hits: list[dict[str, Any]] = []
    body_branch_counts: dict[str, int] = {"ast_If": 0, "ast_IfExp": 0, "np_where": 0}
    body_raw_text_counts: dict[str, int] = {"argmax": 0, "argmin": 0, "argsort": 0, "linalg": 0, "sort": 0}
    scanned: list[str] = []

    for label, fpath in _all_executed_python_files():
        scanned.append(label)
        if not fpath.is_file():
            violations.append({"file": label, "line": 0, "kind": "missing_file", "name": str(fpath)})
            continue
        src = fpath.read_text(encoding="utf-8")
        tree = ast.parse(src)
        assert_lines: list[int] = []
        is_body = label == "d451/d451_body.py"
        if is_body:
            low_src = src.lower()
            for tok in body_raw_text_counts:
                body_raw_text_counts[tok] = int(low_src.count(tok))

        for node in ast.walk(tree):
            if isinstance(node, ast.Assert):
                assert_lines.append(int(node.lineno))
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    full_nm = alias.name.lower()
                    top = full_nm.split(".")[0]
                    if top in FORBIDDEN_IMPORTS or any(f in full_nm for f in FORBIDDEN_IDENTIFIERS):
                        violations.append({"file": label, "line": int(node.lineno), "kind": "import", "name": alias.name})
            elif isinstance(node, ast.ImportFrom):
                mod = (node.module or "").lower()
                top = mod.split(".")[0] if mod else ""
                if top in FORBIDDEN_IMPORTS or any(f in mod for f in FORBIDDEN_IDENTIFIERS):
                    violations.append({"file": label, "line": int(node.lineno), "kind": "import_from", "name": mod})
                for alias in node.names:
                    nm = alias.name.lower()
                    if nm in FORBIDDEN_IMPORTS or nm in FORBIDDEN_IDENTIFIERS:
                        violations.append({"file": label, "line": int(node.lineno), "kind": "import_sym", "name": alias.name})
            elif isinstance(node, ast.FunctionDef):
                ln = node.name.lower()
                if ln in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "func_def", "name": node.name})
                if is_body and ln in BODY_FORBIDDEN_AST_SYMBOLS:
                    body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": node.name})
            elif isinstance(node, ast.Name):
                li = node.id.lower()
                if li in FORBIDDEN_IDENTIFIERS or li in FORBIDDEN_IMPORTS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "name", "name": node.id})
                if is_body and li in BODY_FORBIDDEN_AST_SYMBOLS:
                    body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": node.id})
            elif isinstance(node, ast.Attribute):
                la = node.attr.lower()
                if la in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "attr", "name": node.attr})
                if is_body and la in BODY_FORBIDDEN_AST_SYMBOLS:
                    body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": node.attr})
            elif is_body and isinstance(node, ast.If):
                body_branch_counts["ast_If"] += 1
                bad = _node_mentions_arm_or_regime(node.test)
                if bad:
                    body_arm_regime_branch_hits.append({"line": int(node.lineno), "kind": "ast.If", "names": bad})
            elif is_body and isinstance(node, ast.IfExp):
                body_branch_counts["ast_IfExp"] += 1
                bad = _node_mentions_arm_or_regime(node.test)
                if bad:
                    body_arm_regime_branch_hits.append({"line": int(node.lineno), "kind": "ast.IfExp", "names": bad})
            elif is_body and isinstance(node, ast.Call):
                if isinstance(node.func, ast.Attribute) and node.func.attr == "where":
                    body_branch_counts["np_where"] += 1
                    bad = _node_mentions_arm_or_regime(node)
                    if bad:
                        body_arm_regime_branch_hits.append({"line": int(node.lineno), "kind": "np.where", "names": bad})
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

    raw_zero = all(v == 0 for v in body_raw_text_counts.values())
    return {
        "files_scanned": scanned,
        "n_files_scanned": len(scanned),
        "violations": violations,
        "bare_assert_files": bare_asserts,
        "d451_body_forbidden_hits": body_forbidden_hits,
        "d451_body_arm_regime_branch_hits": body_arm_regime_branch_hits,
        "d451_body_branch_counts": body_branch_counts,
        "d451_body_raw_text_counts": body_raw_text_counts,
        "clean": bool(
            len(violations) == 0
            and len(bare_asserts) == 0
            and len(body_forbidden_hits) == 0
            and len(body_arm_regime_branch_hits) == 0
            and raw_zero
            and len(scanned) >= 12
        ),
    }


def _extract_ints(val: Any, target: set[int], hits: list[tuple[str, int]], loc: str) -> None:
    if isinstance(val, int) and not isinstance(val, bool):
        if val in target:
            hits.append((loc, int(val)))
    elif isinstance(val, list):
        for idx, item in enumerate(val):
            _extract_ints(item, target, hits, f"{loc}[{idx}]")
    elif isinstance(val, dict):
        for k, v in val.items():
            _extract_ints(v, target, hits, f"{loc}.{k}")


def _collect_json_seeds(obj: Any, target: set[int], hits: list[tuple[str, int]], path: str = "") -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).lower() in SEED_KEYS:
                _extract_ints(v, target, hits, f"{path}.{k}")
            else:
                _collect_json_seeds(v, target, hits, f"{path}.{k}")
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            _collect_json_seeds(item, target, hits, f"{path}[{idx}]")


def audit_live_evaluate_single_seed() -> dict[str, Any]:
    """
    Fresh-subprocess `sys.setprofile` runtime audit tracing an ACTUAL full `evaluate_single_seed(45101)`
    execution, verifying ZERO `scipy`/ML/autograd/`pickle`/`_pickle` Python OR C calls.
    """
    hp_path = _PKG_DIR / "artifacts" / "dev_selected_hyperparams.json"
    hp_path_str = str(hp_path) if hp_path.is_file() else ""
    code = "\n".join([
        "import json, pathlib, sys",
        "import numpy as np",
        "before_pickle = ('pickle' in sys.modules) or ('_pickle' in sys.modules)",
        "pickle_calls = []",
        "banned_calls = []",
        "strict_banned = {'scipy','torch','jax','tensorflow','sklearn','keras','transformers','datasets','pyarrow','mlx','autograd','optax','flax','dill','nltk','spacy'}",
        "def _prof(frame, event, arg):",
        "    if event == 'call':",
        "        mod = frame.f_globals.get('__name__', '') or ''",
        "        top = mod.split('.')[0].lower()",
        "        if top in ('pickle', '_pickle'):",
        "            pickle_calls.append(f'py:{mod}.{frame.f_code.co_name}')",
        "        elif top in strict_banned:",
        "            banned_calls.append(f'py:{mod}.{frame.f_code.co_name}')",
        "    elif event == 'c_call':",
        "        mod = (getattr(arg, '__module__', '') or '').split('.')[0].lower()",
        "        if mod in ('pickle', '_pickle'):",
        "            pickle_calls.append(f'c:{mod}.{getattr(arg, \"__name__\", \"\")}')",
        "        elif mod in strict_banned:",
        "            banned_calls.append(f'c:{mod}.{getattr(arg, \"__name__\", \"\")}')",
        "sys.setprofile(_prof)",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "from d451_probes import D451Config, evaluate_single_seed, default_hyperparams_doc",
        f"hp_p = pathlib.Path({hp_path_str!r}) if {bool(hp_path_str)!r} else None",
        "hp = json.loads(hp_p.read_text(encoding='utf-8')) if (hp_p is not None and hp_p.is_file()) else default_hyperparams_doc()",
        "row = evaluate_single_seed(45101, hp, D451Config(), run_unit_checks=True)",
        "sys.setprofile(None)",
        "after_banned = sorted(m for m in sys.modules if m.split('.')[0].lower() in strict_banned)",
        "after_pickle = ('pickle' in sys.modules) or ('_pickle' in sys.modules)",
        "print(json.dumps({",
        "    'seed': int(row['seed']),",
        "    'n_contrasts': len(row['contrasts']),",
        "    'before_pickle_loaded': bool(before_pickle),",
        "    'after_pickle_loaded': bool(after_pickle),",
        "    'pickle_calls': pickle_calls[:10],",
        "    'banned_calls': banned_calls[:10],",
        "    'after_banned_modules': after_banned,",
        "    'zero_scipy_ml_autograd_pickle_confirmed': bool(len(pickle_calls)==0 and len(banned_calls)==0 and len(after_banned)==0 and (before_pickle or (not after_pickle))),",
        "}))",
    ])
    env = dict(os.environ)
    env.update({
        "PYTHONDONTWRITEBYTECODE": "1",
        "OMP_NUM_THREADS": "1",
        "OPENBLAS_NUM_THREADS": "1",
        "MKL_NUM_THREADS": "1",
        "NUMBA_NUM_THREADS": "1",
        "VECLIB_MAXIMUM_THREADS": "1",
        "NUMEXPR_NUM_THREADS": "1",
    })
    proc = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        return {
            "zero_scipy_ml_autograd_pickle_confirmed": False,
            "returncode": int(proc.returncode),
            "stderr": proc.stderr[-1500:],
        }
    return json.loads(proc.stdout.strip().splitlines()[-1])


def run_disjointness_and_purity_audit() -> dict[str, Any]:
    dev_set = set(DEV_SEEDS)
    fresh_set = set(FRESH_SEEDS)
    all_target = dev_set | fresh_set
    self_disjoint = len(dev_set & fresh_set) == 0

    prior_overlaps: dict[str, list[int]] = {}
    for stage_lbl, p_seeds in PRIOR_STAGE_SEEDS.items():
        ov = sorted(all_target & set(p_seeds))
        if ov:
            prior_overlaps[stage_lbl] = ov

    # Scan repo JSON & PY files outside d451 for any accidental overlap with FRESH_SEEDS or DEV_SEEDS
    repo_json_hits: list[dict[str, Any]] = []
    repo_py_hits: list[dict[str, Any]] = []
    n_json_scanned = 0
    n_py_scanned = 0
    studies_root = _PKG_DIR.parent
    d451_resolved = _PKG_DIR.resolve()
    target_strs = [str(s) for s in sorted(all_target)]

    for root, dirs, files in os.walk(studies_root):
        dirs[:] = [d for d in dirs if d not in _SKIP_DIRS]
        rpath = Path(root).resolve()
        if rpath == d451_resolved or d451_resolved in rpath.parents:
            continue
        for fname in files:
            fpath = rpath / fname
            if fname.endswith(".json"):
                n_json_scanned += 1
                try:
                    raw = fpath.read_text(encoding="utf-8", errors="ignore")
                except OSError:
                    continue
                if any(ts in raw for ts in target_strs):
                    try:
                        parsed = json.loads(raw)
                        hits: list[tuple[str, int]] = []
                        _collect_json_seeds(parsed, all_target, hits)
                        if hits:
                            repo_json_hits.append({"file": str(fpath.relative_to(_REPO_ROOT)), "hits": hits[:10]})
                    except Exception:
                        pass
            elif fname.endswith(".py"):
                n_py_scanned += 1
                try:
                    raw = fpath.read_text(encoding="utf-8", errors="ignore")
                except OSError:
                    continue
                if any(ts in raw for ts in target_strs):
                    try:
                        tree = ast.parse(raw)
                        int_hits = sorted({
                            int(node.value)
                            for node in ast.walk(tree)
                            if isinstance(node, ast.Constant)
                            and isinstance(node.value, int)
                            and not isinstance(node.value, bool)
                            and int(node.value) in all_target
                        })
                        if int_hits:
                            repo_py_hits.append({"file": str(fpath.relative_to(_REPO_ROOT)), "seeds": int_hits[:10]})
                    except SyntaxError:
                        pass

    ast_audit = audit_pure_physics_ast()
    live_audit = audit_live_evaluate_single_seed()

    disjoint_clean = bool(
        self_disjoint
        and len(prior_overlaps) == 0
        and len(repo_json_hits) == 0
        and len(repo_py_hits) == 0
    )
    return {
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "self_disjoint": self_disjoint,
        "n_prior_stages_checked": len(PRIOR_STAGE_SEEDS),
        "prior_stage_overlaps": prior_overlaps,
        "n_studies_json_scanned": int(n_json_scanned),
        "n_studies_py_scanned": int(n_py_scanned),
        "repo_json_overlaps": repo_json_hits,
        "repo_py_overlaps": repo_py_hits,
        "clean": disjoint_clean,
        "bare_assert_files": ast_audit["bare_assert_files"],
        "d451_body_forbidden_hits": ast_audit["d451_body_forbidden_hits"],
        "d451_body_arm_regime_branch_hits": ast_audit["d451_body_arm_regime_branch_hits"],
        "d451_body_branch_counts": ast_audit["d451_body_branch_counts"],
        "d451_body_raw_text_counts": ast_audit["d451_body_raw_text_counts"],
        "pure_physics_ast_audit": ast_audit,
        "live_runtime_evaluate_seed": live_audit,
    }


__all__ = [
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIOR_STAGE_SEEDS",
    "audit_contrast_nonredundancy",
    "audit_live_evaluate_single_seed",
    "audit_pure_physics_ast",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "exact_student_t_975",
    "exact_wilcoxon_signed_rank_detail",
    "holm_bonferroni",
    "pearson_r_safe",
    "run_disjointness_and_purity_audit",
    "summarize_paired_diffs",
]
