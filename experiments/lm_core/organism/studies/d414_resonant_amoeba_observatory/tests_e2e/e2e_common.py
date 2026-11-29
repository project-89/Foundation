"""Common utilities, audits, server/WS/CDP harnesses, and progressive probes for Stage 2 E2E tests."""

from __future__ import annotations

import os

THREAD_ENV_PIN: dict[str, str] = {
    "OMP_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "NUMBA_NUM_THREADS": "1",
    "VECLIB_MAXIMUM_THREADS": "1",
}
for _env_k, _env_v in THREAD_ENV_PIN.items():
    os.environ[_env_k] = _env_v

import ast
import base64
import contextlib
import copy
import dataclasses
import hashlib
import importlib
import io
import json
import math
import re
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable, Iterable

import numpy as np
from PIL import Image
from websockets.sync.client import connect as ws_connect


TESTS_DIR: Path = Path(__file__).resolve().parent
STUDY_DIR: Path = TESTS_DIR.parent
STUDIES_ROOT: Path = STUDY_DIR.parent
CHROME_PATH: str = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

E2E_SEEDS: list[int] = [24101, 24102, 24103, 24104, 24105, 24106, 24107, 24108, 24109, 24110]
DEV_SEEDS: list[int] = [14101, 14102, 14103, 14104, 14105]
FRESH_SEEDS: list[int] = list(range(3001, 3021))

SEED_KEYS: set[str] = {
    "seed",
    "root_seed",
    "seeds",
    "fresh_seeds",
    "dev_seeds",
    "archived_v2_seeds",
    "archived_v3_seeds",
}

FORBIDDEN_AI_MODULES: set[str] = {
    "torch",
    "tensorflow",
    "tf",
    "keras",
    "jax",
    "flax",
    "optax",
    "equinox",
    "haiku",
    "sklearn",
    "scikit_learn",
    "transformers",
    "diffusers",
    "openai",
    "anthropic",
    "langchain",
    "llama_index",
    "lightning",
    "pytorch_lightning",
    "xgboost",
    "lightgbm",
    "catboost",
    "stable_baselines3",
    "gymnasium",
    "ray",
}

FORBIDDEN_CDN_HOSTS: set[str] = {
    "fonts.googleapis.com",
    "fonts.gstatic.com",
    "cdn.jsdelivr.net",
    "unpkg.com",
    "cdnjs.cloudflare.com",
    "ajax.googleapis.com",
    "code.jquery.com",
}

ALLOWED_URL_HOSTS: set[str] = {
    "127.0.0.1",
    "localhost",
    "::1",
    "[::1]",
    "www.w3.org",
}

REFERENCE_COUPLED_TOKENS: tuple[str, ...] = (
    "living-web-lattice",
    "mindscope",
    "substrate_lab",
)

M1_REQUIRED_FILES: tuple[str, ...] = (
    "d414_amoeba_engine.py",
    "d414_world.py",
    "d414_tasks.py",
    "check_seed_disjointness.py",
    "PREREGISTRATION.md",
    "PREREG_LOCK.json",
)

M2_REQUIRED_FILES: tuple[str, ...] = (
    "run_d414.py",
    "run_d414_dev.py",
    "artifacts/confirmatory_results.json",
    "artifacts/py_pyo_parity.json",
    "REPORT.md",
)

M3_REQUIRED_FILES: tuple[str, ...] = (
    "server.py",
    "web/index.html",
    "web/js/app.js",
    "web/js/petri_view.js",
    "web/js/brain3d.js",
    "web/js/telemetry.js",
    "web/vendor/three/build/three.module.js",
)


class E2ECheckError(AssertionError):
    """Explicit exception raised by _check helpers (immune to python3 -O)."""


class SkipNotBuilt(Exception):
    """Raised when a test's required target milestone artifacts do not yet exist."""

    def __init__(self, missing_files: list[str], reason: str = "") -> None:
        self.missing_files = list(missing_files)
        self.reason = reason or f"Missing unbuilt milestone files: {', '.join(self.missing_files)}"
        super().__init__(self.reason)


def _check(cond: bool, msg: str) -> None:
    if not cond:
        raise E2ECheckError(msg)


def _check_finite(val: Any, msg: str = "") -> float:
    _check(isinstance(val, (int, float)) and not isinstance(val, bool), f"{msg}: expected numeric, got {type(val).__name__}")
    fval = float(val)
    _check(math.isfinite(fval), f"{msg}: expected finite float, got {val!r}")
    return fval


def _check_close(a: float, b: float, rtol: float = 1e-6, atol: float = 1e-9, msg: str = "") -> None:
    fa = _check_finite(a, f"{msg} (lhs)")
    fb = _check_finite(b, f"{msg} (rhs)")
    if not math.isclose(fa, fb, rel_tol=rtol, abs_tol=atol):
        raise E2ECheckError(f"{msg}: {fa!r} != {fb!r} (rtol={rtol}, atol={atol})")


def _check_raises(
    exc_types: tuple[type[BaseException], ...] | type[BaseException],
    fn: Callable[[], Any],
    msg: str = "",
) -> BaseException:
    try:
        res = fn()
    except exc_types as exc:
        return exc
    except BaseException as exc:
        raise E2ECheckError(f"{msg}: expected {exc_types!r}, got {type(exc).__name__}: {exc}") from exc
    raise E2ECheckError(f"{msg}: expected {exc_types!r} to be raised, but returned {res!r}")


def pinned_env(extra: dict[str, str] | None = None) -> dict[str, str]:
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)
    if extra:
        env.update(extra)
    return env


@contextlib.contextmanager
def managed_temp_dir(prefix: str = "d414_e2e_") -> Any:
    override = os.environ.get("D414_E2E_TMPDIR")
    if override:
        base = Path(override)
        base.mkdir(parents=True, exist_ok=True)
    else:
        scratch = Path.home() / ".gemini" / "antigravity" / "scratch"
        if scratch.is_dir():
            base = scratch / "teamwork_tmp" / "d414_e2e"
            base.mkdir(parents=True, exist_ok=True)
        else:
            base = None
    tmp_path = Path(tempfile.mkdtemp(prefix=prefix, dir=str(base) if base else None))
    try:
        yield tmp_path
    finally:
        shutil.rmtree(tmp_path, ignore_errors=True)


def alloc_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def ensure_study_on_sys_path() -> None:
    s_dir = str(STUDY_DIR)
    if s_dir not in sys.path:
        sys.path.insert(0, s_dir)


def import_study_module(name: str) -> Any:
    ensure_study_on_sys_path()
    if name in sys.modules:
        return importlib.reload(sys.modules[name])
    return importlib.import_module(name)


def probe_milestones(study_dir: Path = STUDY_DIR) -> dict[str, Any]:
    def _check_list(rel_paths: tuple[str, ...]) -> dict[str, Any]:
        missing = [rel for rel in rel_paths if not (study_dir / rel).exists()]
        return {"ready": len(missing) == 0, "missing": missing, "checked": list(rel_paths)}

    m1 = _check_list(M1_REQUIRED_FILES)
    m2 = _check_list(M2_REQUIRED_FILES)
    m3 = _check_list(M3_REQUIRED_FILES)
    chrome_ok = Path(CHROME_PATH).is_file()
    if not chrome_ok:
        m3["browser_ready"] = False
        m3["missing_browser"] = CHROME_PATH
    else:
        m3["browser_ready"] = True
        m3["missing_browser"] = None

    return {
        "M1": m1,
        "M2": m2,
        "M3": m3,
        "chrome_available": chrome_ok,
    }


def require_milestones(
    milestones: tuple[str, ...],
    require_chrome: bool = False,
    extra_files: tuple[str, ...] = (),
    study_dir: Path = STUDY_DIR,
) -> None:
    status = probe_milestones(study_dir)
    missing: list[str] = []
    for m in milestones:
        info = status.get(m)
        if info is None:
            raise ValueError(f"Unknown milestone key: {m}")
        missing.extend(info["missing"])
    for rel in extra_files:
        if not (study_dir / rel).exists():
            missing.append(rel)
    if require_chrome and not status["chrome_available"]:
        missing.append(CHROME_PATH)
    if missing:
        raise SkipNotBuilt(missing)


def audit_zero_bare_asserts(study_dir: Path = STUDY_DIR) -> dict[str, Any]:
    py_files = sorted(study_dir.rglob("*.py")) if study_dir.exists() else []
    hits: list[dict[str, Any]] = []
    syntax_errors: list[dict[str, str]] = []
    for path in py_files:
        try:
            src = path.read_text(encoding="utf-8")
            tree = ast.parse(src, filename=str(path))
        except SyntaxError as exc:
            syntax_errors.append({"file": str(path), "error": str(exc)})
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Assert):
                hits.append({"file": str(path.relative_to(study_dir)), "line": int(node.lineno)})
    return {
        "files_scanned": len(py_files),
        "assert_count": len(hits),
        "hits": hits,
        "syntax_errors": syntax_errors,
        "ok": len(hits) == 0 and len(syntax_errors) == 0,
    }


def audit_no_ai_or_cdn(study_dir: Path = STUDY_DIR) -> dict[str, Any]:
    py_files = sorted(study_dir.rglob("*.py")) if study_dir.exists() else []
    ai_hits: list[dict[str, Any]] = []
    for path in py_files:
        try:
            src = path.read_text(encoding="utf-8")
            tree = ast.parse(src, filename=str(path))
        except SyntaxError:
            continue
        rel = str(path.relative_to(study_dir))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0]
                    if top in FORBIDDEN_AI_MODULES:
                        ai_hits.append({"file": rel, "line": int(node.lineno), "module": alias.name})
            elif isinstance(node, ast.ImportFrom) and node.module:
                top = node.module.split(".")[0]
                if top in FORBIDDEN_AI_MODULES:
                    ai_hits.append({"file": rel, "line": int(node.lineno), "module": node.module})
            elif isinstance(node, ast.Call):
                func_name = ""
                if isinstance(node.func, ast.Name):
                    func_name = node.func.id
                elif isinstance(node.func, ast.Attribute):
                    func_name = node.func.attr
                if func_name in {"__import__", "import_module"} and node.args:
                    arg0 = node.args[0]
                    if isinstance(arg0, ast.Constant) and isinstance(arg0.value, str):
                        top = arg0.value.split(".")[0]
                        if top in FORBIDDEN_AI_MODULES:
                            ai_hits.append({"file": rel, "line": int(node.lineno), "module": arg0.value})

    cdn_hits: list[dict[str, Any]] = []
    web_dir = study_dir / "web"
    url_re = re.compile(r"""(?:https?:|wss?:)//([A-Za-z0-9\.\-\:\[\]]+)""", re.IGNORECASE)
    proto_rel_cdn_re = re.compile(r"""(?:src|href)\s*=\s*["']//([^/"']+)""", re.IGNORECASE)
    if web_dir.is_dir():
        for ext in ("*.html", "*.htm", "*.js", "*.mjs", "*.css"):
            for path in sorted(web_dir.rglob(ext)):
                rel = str(path.relative_to(study_dir))
                if "web/vendor/" in rel.replace("\\", "/"):
                    continue
                text = path.read_text(encoding="utf-8", errors="ignore")
                for line_idx, line in enumerate(text.splitlines(), start=1):
                    for m in url_re.finditer(line):
                        host = m.group(1).split(":")[0].lower()
                        if host not in ALLOWED_URL_HOSTS:
                            cdn_hits.append({"file": rel, "line": line_idx, "url": m.group(0), "host": host})
                    for m in proto_rel_cdn_re.finditer(line):
                        host = m.group(1).split(":")[0].lower()
                        if host not in ALLOWED_URL_HOSTS:
                            cdn_hits.append({"file": rel, "line": line_idx, "url": f"//{host}", "host": host})

    return {
        "py_files_scanned": len(py_files),
        "ai_hits": ai_hits,
        "cdn_hits": cdn_hits,
        "ok": len(ai_hits) == 0 and len(cdn_hits) == 0,
    }


def _collect_json_seed_ints(obj: Any, out: set[int]) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in SEED_KEYS:
                if isinstance(v, int) and not isinstance(v, bool):
                    out.add(v)
                elif isinstance(v, list):
                    for item in v:
                        if isinstance(item, int) and not isinstance(item, bool):
                            out.add(item)
            _collect_json_seed_ints(v, out)
    elif isinstance(obj, list):
        for item in obj:
            _collect_json_seed_ints(item, out)


def audit_e2e_seed_disjointness(
    candidate_seeds: Iterable[int] = E2E_SEEDS,
    study_dir: Path = STUDY_DIR,
    studies_root: Path = STUDIES_ROOT,
) -> dict[str, Any]:
    e2e_set = set(int(s) for s in candidate_seeds)
    json_ints: set[int] = set()
    py_ints: set[int] = set()
    json_scanned = 0
    py_scanned = 0

    if studies_root.is_dir():
        for path in sorted(studies_root.rglob("*.json")):
            try:
                resolved = path.resolve()
            except OSError:
                resolved = path
            if study_dir in resolved.parents or resolved == study_dir:
                continue
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            json_scanned += 1
            _collect_json_seed_ints(data, json_ints)

        for path in sorted(studies_root.rglob("*.py")):
            try:
                resolved = path.resolve()
            except OSError:
                resolved = path
            if study_dir in resolved.parents or resolved == study_dir:
                continue
            try:
                tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            except (OSError, SyntaxError):
                continue
            py_scanned += 1
            for node in ast.walk(tree):
                if isinstance(node, ast.Constant) and isinstance(node.value, int) and not isinstance(node.value, bool):
                    py_ints.add(int(node.value))

    prereg_ints: set[int] = set()
    prereg_lock = study_dir / "PREREG_LOCK.json"
    if prereg_lock.is_file():
        try:
            lock_data = json.loads(prereg_lock.read_text(encoding="utf-8"))
            _collect_json_seed_ints(lock_data, prereg_ints)
        except (OSError, json.JSONDecodeError):
            pass

    overlap_dev = sorted(e2e_set & set(DEV_SEEDS))
    overlap_fresh = sorted(e2e_set & set(FRESH_SEEDS))
    overlap_json = sorted(e2e_set & json_ints)
    overlap_py = sorted(e2e_set & py_ints)
    overlap_prereg = sorted(e2e_set & prereg_ints)

    ok = not (overlap_dev or overlap_fresh or overlap_json or overlap_py or overlap_prereg)
    return {
        "e2e_seeds": sorted(e2e_set),
        "json_files_scanned": json_scanned,
        "py_files_scanned": py_scanned,
        "overlap_dev": overlap_dev,
        "overlap_fresh": overlap_fresh,
        "overlap_json": overlap_json,
        "overlap_py": overlap_py,
        "overlap_prereg": overlap_prereg,
        "ok": ok,
    }


def strip_wall_clock_fields(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {
            k: strip_wall_clock_fields(v)
            for k, v in obj.items()
            if k not in {"duration_s", "elapsed_s", "timestamp", "wall_time_s", "created_at", "utc"}
        }
    if isinstance(obj, list):
        return [strip_wall_clock_fields(v) for v in obj]
    return obj


def verify_py_pyo_snippet(code: str, cwd: Path = STUDY_DIR, timeout: float = 120.0) -> dict[str, Any]:
    env = pinned_env({"PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(STUDY_DIR)})
    proc_py = subprocess.run(
        [sys.executable, "-c", code],
        cwd=str(cwd),
        env=env,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    proc_pyo = subprocess.run(
        [sys.executable, "-O", "-c", code],
        cwd=str(cwd),
        env=env,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    _check(proc_py.returncode == 0, f"python3 exited {proc_py.returncode}: {proc_py.stderr.strip()}")
    _check(proc_pyo.returncode == 0, f"python3 -O exited {proc_pyo.returncode}: {proc_pyo.stderr.strip()}")
    py_json = strip_wall_clock_fields(json.loads(proc_py.stdout))
    pyo_json = strip_wall_clock_fields(json.loads(proc_pyo.stdout))
    py_canon = json.dumps(py_json, sort_keys=True)
    pyo_canon = json.dumps(pyo_json, sort_keys=True)
    _check(py_canon == pyo_canon, "python3 vs python3 -O JSON outputs differ")
    return {"py": py_json, "pyO": pyo_json, "identical": True}


def http_request(
    url: str,
    method: str = "GET",
    body: bytes | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 5.0,
) -> tuple[int, dict[str, str], bytes]:
    req = urllib.request.Request(url, data=body, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            hdrs = {k.lower(): v for k, v in resp.headers.items()}
            return int(resp.status), hdrs, resp.read()
    except urllib.error.HTTPError as err:
        hdrs = {k.lower(): v for k, v in err.headers.items()} if err.headers else {}
        return int(err.code), hdrs, err.read()


def http_get_json(url: str, timeout: float = 5.0) -> tuple[int, dict[str, str], Any]:
    status, hdrs, raw = http_request(url, method="GET", timeout=timeout)
    data = json.loads(raw.decode("utf-8")) if raw else None
    return status, hdrs, data


def make_probe_observation(
    goal: tuple[float, float] = (0.55, 0.40),
    nutrients: list[tuple[float, float]] | None = None,
    toxins: list[tuple[float, float]] | None = None,
    distractors: list[tuple[float, float]] | None = None,
    reward: float = 0.0,
    viability: float = 1.0,
    pose: tuple[float, float, float] = (0.0, 0.0, 0.0),
    step_idx: int = 0,
    manifold_mode: str | None = None,
    last_outcome: float | None = None,
    polarity_flipped: bool = False,
    flipped_phasor: list[float] | None = None,
    flipped_reward: float = 0.0,
    sensory_phasor: list[float] | None = None,
) -> dict[str, Any]:
    nuts = list(nutrients) if nutrients is not None else [(0.45, 0.35)]
    toxs = list(toxins) if toxins is not None else [(-0.45, -0.35)]
    dists = list(distractors) if distractors is not None else []
    px, py, _ = float(pose[0]), float(pose[1]), float(pose[2])
    dx_g = float(goal[0]) - px
    dy_g = float(goal[1]) - py
    ang_g = math.atan2(dy_g, dx_g)
    dist_g = math.hypot(dx_g, dy_g)
    nx, ny = nuts[0] if nuts else (float(goal[0]), float(goal[1]))
    ang_n = math.atan2(float(ny) - py, float(nx) - px)
    dist_n = math.hypot(float(nx) - px, float(ny) - py)
    tx, ty = toxs[0] if toxs else (px - 0.5, py - 0.5)
    ang_t = math.atan2(float(ty) - py, float(tx) - px)
    dist_t = math.hypot(float(tx) - px, float(ty) - py)

    if sensory_phasor is not None:
        ph = [float(v) for v in sensory_phasor]
    else:
        ph = []
        for k in range(4):
            ph.append(ang_g + 0.30 * (k - 1.5) + 0.25 * min(1.0, dist_g))
        for k in range(4):
            ph.append(ang_n + 0.30 * (k - 1.5) + 0.25 * min(1.0, dist_n))
        for k in range(4):
            ph.append(ang_t + 0.30 * (k - 1.5) - 0.50 * max(0.0, 0.5 - dist_t))
        for k in range(4):
            ph.append(0.15 * float(len(dists)) * (k + 1))
        ph = [((v + math.pi) % (2.0 * math.pi)) - math.pi if math.isfinite(v) else v for v in ph]

    def _coset(cx: float, cy: float) -> int:
        if not (math.isfinite(cx) and math.isfinite(cy)):
            return 0
        ix = min(3, max(0, int((cx + 1.0) / 2.0 * 4.0)))
        iy = min(3, max(0, int((cy + 1.0) / 2.0 * 4.0)))
        return ix * 4 + iy

    outcome_val = float(reward) if last_outcome is None else float(last_outcome)
    obs: dict[str, Any] = {
        "ablation_class": "nonlanguage",
        "step": int(step_idx),
        "t": round(int(step_idx) * 0.05, 6),
        "sensory_phasor": ph,
        "sector_id": _coset(px, py),
        "goal_sector_id": _coset(float(goal[0]), float(goal[1])),
        "goal_vec": [dx_g, dy_g],
        "viability": float(viability),
        "last_outcome": outcome_val,
        "polarity_flipped": bool(polarity_flipped),
        "flipped_phasor": [float(v) for v in flipped_phasor] if flipped_phasor is not None else None,
        "flipped_reward": float(flipped_reward),
    }
    if manifold_mode is not None:
        obs["manifold_mode"] = str(manifold_mode)
    return obs


def get_dish_amoeba(dish: dict[str, Any]) -> dict[str, Any]:
    amoeba = dish.get("amoeba")
    if isinstance(amoeba, dict):
        return amoeba
    return dish


def _normalize_dish_snapshot(snap: dict[str, Any]) -> dict[str, Any]:
    out = copy.deepcopy(snap)
    amoeba = out.get("amoeba")
    if isinstance(amoeba, dict):
        for k in ("x", "y", "heading", "vx", "vy", "mode", "viability", "contour_radii"):
            if k in amoeba and k not in out:
                out[k] = copy.deepcopy(amoeba[k])
    else:
        amoeba_sub: dict[str, Any] = {}
        for k in ("x", "y", "heading", "vx", "vy", "mode", "viability", "contour_radii"):
            if k in out:
                amoeba_sub[k] = copy.deepcopy(out[k])
        if amoeba_sub:
            out["amoeba"] = amoeba_sub
    return out


def get_world_snapshot(world: Any) -> dict[str, Any]:
    for attr in ("get_dish_snapshot", "get_snapshot", "snapshot", "get_state", "state_dict", "to_dict"):
        fn = getattr(world, attr, None)
        if callable(fn):
            res = fn()
            if isinstance(res, dict):
                return _normalize_dish_snapshot(res)
    out: dict[str, Any] = {}
    for key in ("x", "y", "heading", "vx", "vy", "mode", "viability", "contour_radii", "feelers", "entities", "manifold_mode"):
        if hasattr(world, key):
            out[key] = copy.deepcopy(getattr(world, key))
    return _normalize_dish_snapshot(out)


def get_world_observation(world: Any) -> dict[str, Any]:
    for attr in ("get_observation", "observe", "observation"):
        fn = getattr(world, attr, None)
        if callable(fn):
            res = fn()
            if isinstance(res, dict):
                return res
    snap = get_world_snapshot(world)
    am = get_dish_amoeba(snap)
    entities = snap.get("entities", [])
    goal = snap.get("goal")
    nuts = []
    toxs = []
    dists = []
    for ent in entities:
        kind = ent.get("kind")
        pos = [float(ent.get("x", 0.0)), float(ent.get("y", 0.0))]
        if kind == "goal":
            goal = pos
        elif kind == "nutrient":
            nuts.append(pos)
        elif kind == "toxin":
            toxs.append(pos)
        elif kind == "distractor":
            dists.append(pos)
    gx, gy = (goal[0], goal[1]) if isinstance(goal, (list, tuple)) and len(goal) >= 2 else (0.5, 0.5)
    return make_probe_observation(
        goal=(gx, gy),
        nutrients=[(p[0], p[1]) for p in nuts],
        toxins=[(p[0], p[1]) for p in toxs],
        distractors=[(p[0], p[1]) for p in dists],
        viability=float(am.get("viability", 1.0)),
        pose=(float(am.get("x", 0.0)), float(am.get("y", 0.0)), float(am.get("heading", 0.0))),
        manifold_mode=snap.get("manifold_mode"),
    )


def step_coupled(world: Any, amoeba: Any) -> dict[str, Any]:
    obs = get_world_observation(world)
    act = amoeba.step(obs)
    apply_fn = getattr(world, "apply_action", None)
    step_fn = getattr(world, "step", None)
    if callable(apply_fn):
        w_res = apply_fn(act)
    elif callable(step_fn):
        w_res = step_fn(act)
    else:
        raise E2ECheckError("World object has neither apply_action() nor step() method for step_coupled")
    obs_cons = getattr(amoeba, "observe_consequence", None)
    if callable(obs_cons) and isinstance(w_res, dict):
        obs_cons(w_res)
    return {
        "obs": obs,
        "action": act,
        "world": get_world_snapshot(world),
        "brain": amoeba.get_brain_snapshot(),
        "step_result": w_res,
    }


def validate_brain_snapshot(snap: dict[str, Any]) -> None:
    _check(isinstance(snap, dict), "brain snapshot must be a dict")
    for k in ("oscillators", "edges", "constellations", "telemetry"):
        _check(k in snap, f"brain snapshot missing key {k!r}")

    oscs = snap["oscillators"]
    _check(isinstance(oscs, list) and len(oscs) > 0, "brain.oscillators must be a non-empty list")
    first_osc = oscs[0]
    for ok_key in ("id", "module", "pos", "phase", "amp", "pulse_onset", "pulse_wc", "pulse_elig", "pulse_rollout", "pulse_memory"):
        _check(ok_key in first_osc, f"oscillator missing key {ok_key!r}")
    _check(isinstance(first_osc["pos"], (list, tuple)) and len(first_osc["pos"]) == 3, "oscillator pos must have len 3")
    for coord in first_osc["pos"]:
        _check_finite(coord, "oscillator.pos")
    _check_finite(first_osc["phase"], "oscillator.phase")
    _check_finite(first_osc["amp"], "oscillator.amp")

    edges = snap["edges"]
    _check(isinstance(edges, list), "brain.edges must be a list")
    if edges:
        e0 = edges[0]
        for ek in ("i", "j", "weight", "c4_delta", "torque", "constellation_id"):
            _check(ek in e0, f"edge missing key {ek!r}")
        _check_finite(e0["weight"], "edge.weight")
        _check_finite(e0["c4_delta"], "edge.c4_delta")
        _check_finite(e0["torque"], "edge.torque")

    const = snap["constellations"]
    _check(isinstance(const, dict), "brain.constellations must be a dict")
    for ck in ("active_type", "node_ids", "intensity", "flash_events"):
        _check(ck in const, f"constellations missing key {ck!r}")
    _check_finite(const["intensity"], "constellations.intensity")

    tel = snap["telemetry"]
    _check(isinstance(tel, dict), "brain.telemetry must be a dict")
    required_tel = (
        "step",
        "t",
        "coherence",
        "energy",
        "fhn_flux",
        "viability",
        "think_cost",
        "act_cost",
        "mode",
        "plan_success_rate",
        "wc_norm",
        "elig_norm",
        "c4_edge_count",
        "c4_mean_weight",
        "ep_invariant_ok",
        "interventions",
    )
    for tk in required_tel:
        _check(tk in tel, f"telemetry missing key {tk!r}")
    for num_k in ("step", "t", "coherence", "energy", "fhn_flux", "viability", "think_cost", "act_cost", "plan_success_rate", "wc_norm", "elig_norm", "c4_edge_count", "c4_mean_weight"):
        _check_finite(tel[num_k], f"telemetry.{num_k}")
    _check(isinstance(tel["ep_invariant_ok"], bool), "telemetry.ep_invariant_ok must be bool")
    _check(isinstance(tel["interventions"], dict), "telemetry.interventions must be dict")


def validate_dish_snapshot(dish: dict[str, Any]) -> None:
    _check(isinstance(dish, dict), "dish snapshot must be a dict")
    _check("manifold_mode" in dish, "dish missing key 'manifold_mode'")
    _check(dish["manifold_mode"] in ("matched", "wrong"), f"dish.manifold_mode invalid: {dish['manifold_mode']!r}")
    _check("feelers" in dish, "dish missing key 'feelers'")
    _check("entities" in dish, "dish missing key 'entities'")
    amoeba = dish["amoeba"] if isinstance(dish.get("amoeba"), dict) else dish
    for k in ("x", "y", "heading", "vx", "vy", "mode", "viability", "contour_radii"):
        _check(k in amoeba, f"dish.amoeba missing key {k!r}")
    for nk in ("x", "y", "heading", "vx", "vy", "viability"):
        _check_finite(amoeba[nk], f"dish.amoeba.{nk}")
    _check(amoeba["mode"] in ("think", "act"), f"dish.amoeba.mode invalid: {amoeba['mode']!r}")
    _check(isinstance(amoeba["contour_radii"], list) and len(amoeba["contour_radii"]) > 0, "dish.amoeba.contour_radii must be non-empty list")
    _check(isinstance(dish["feelers"], list), "dish.feelers must be list")
    _check(isinstance(dish["entities"], list) and len(dish["entities"]) > 0, "dish.entities must be non-empty list")
    for ent in dish["entities"]:
        for ek in ("id", "kind", "x", "y", "value", "radius"):
            _check(ek in ent, f"entity missing key {ek!r}")
        _check_finite(ent["x"], "entity.x")
        _check_finite(ent["y"], "entity.y")
        _check_finite(ent["value"], "entity.value")
        _check_finite(ent["radius"], "entity.radius")


class ServerHarness:
    """Subprocess manager for server.py on an ephemeral localhost port with temp log files."""

    def __init__(
        self,
        study_dir: Path = STUDY_DIR,
        seed: int = 24101,
        port: int | None = None,
        startup_timeout: float = 15.0,
    ) -> None:
        self.study_dir = study_dir
        self.seed = int(seed)
        self.port = int(port) if port is not None else alloc_free_port()
        self.startup_timeout = float(startup_timeout)
        self.proc: subprocess.Popen[bytes] | None = None
        self._tmp_ctx: Any = None
        self._tmp_dir: Path | None = None
        self._stdout_f: Any = None
        self._stderr_f: Any = None

    @property
    def base_url(self) -> str:
        return f"http://127.0.0.1:{self.port}"

    @property
    def ws_url(self) -> str:
        return f"ws://127.0.0.1:{self.port}/ws"

    def _read_logs_tail(self, max_chars: int = 2000) -> str:
        parts: list[str] = []
        if self._tmp_dir is not None:
            for name in ("stderr.log", "stdout.log"):
                p = self._tmp_dir / name
                if p.is_file():
                    txt = p.read_text(encoding="utf-8", errors="replace")
                    if txt:
                        parts.append(f"[{name}]\n{txt[-max_chars:]}")
        return "\n".join(parts)

    def __enter__(self) -> "ServerHarness":
        self._tmp_ctx = managed_temp_dir(prefix="d414_srv_")
        self._tmp_dir = self._tmp_ctx.__enter__()
        self._stdout_f = (self._tmp_dir / "stdout.log").open("wb")
        self._stderr_f = (self._tmp_dir / "stderr.log").open("wb")
        cmd = [
            sys.executable,
            str(self.study_dir / "server.py"),
            "--host",
            "127.0.0.1",
            "--port",
            str(self.port),
            "--seed",
            str(self.seed),
        ]
        self.proc = subprocess.Popen(
            cmd,
            cwd=str(self.study_dir),
            env=pinned_env(),
            stdout=self._stdout_f,
            stderr=self._stderr_f,
            start_new_session=True,
        )
        deadline = time.monotonic() + self.startup_timeout
        last_err = ""
        while time.monotonic() < deadline:
            rc = self.proc.poll()
            if rc is not None:
                logs = self._read_logs_tail()
                raise RuntimeError(f"server.py exited prematurely with rc={rc}\n{logs}")
            try:
                status, _, data = http_get_json(f"{self.base_url}/api/health", timeout=1.0)
                if status == 200 and isinstance(data, dict) and data.get("status") == "ok":
                    return self
                last_err = f"status={status} body={data!r}"
            except Exception as exc:
                last_err = str(exc)
            time.sleep(0.1)
        logs = self._read_logs_tail()
        raise TimeoutError(f"server.py did not become healthy within {self.startup_timeout}s ({last_err})\n{logs}")

    def stop_gracefully(self, timeout: float = 5.0) -> int:
        if self.proc is None:
            return 0
        if self.proc.poll() is None:
            try:
                os.killpg(self.proc.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            try:
                self.proc.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(self.proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                self.proc.wait(timeout=2.0)
        return int(self.proc.returncode or 0)

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        try:
            self.stop_gracefully(timeout=4.0)
        finally:
            if self._stdout_f is not None:
                self._stdout_f.close()
            if self._stderr_f is not None:
                self._stderr_f.close()
            if self._tmp_ctx is not None:
                self._tmp_ctx.__exit__(exc_type, exc, tb)


class WSClient:
    """Synchronous WebSocket client helper using websockets.sync.client."""

    def __init__(self, url: str, timeout: float = 5.0) -> None:
        self.url = url
        self.timeout = float(timeout)
        self.ws = ws_connect(url, open_timeout=self.timeout, close_timeout=2.0, max_size=8 * 1024 * 1024)

    def __enter__(self) -> "WSClient":
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    def close(self) -> None:
        try:
            self.ws.close()
        except Exception:
            pass

    def send_cmd(self, cmd: dict[str, Any]) -> None:
        self.ws.send(json.dumps(cmd))

    def send_raw(self, payload: str | bytes) -> None:
        self.ws.send(payload)

    def recv_json(self, timeout: float | None = None) -> dict[str, Any]:
        raw = self.ws.recv(timeout=timeout if timeout is not None else self.timeout)
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8", errors="replace")
        return json.loads(raw)

    def recv_snapshot(self, timeout: float = 4.0) -> dict[str, Any]:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            rem = max(0.05, deadline - time.monotonic())
            msg = self.recv_json(timeout=rem)
            if isinstance(msg, dict) and msg.get("type") == "snapshot":
                return msg
        raise TimeoutError(f"Did not receive snapshot within {timeout}s")

    def recv_until_step_at_least(self, target_step: int, timeout: float = 5.0) -> dict[str, Any]:
        deadline = time.monotonic() + timeout
        last_snap: dict[str, Any] = {}
        while time.monotonic() < deadline:
            snap = self.recv_snapshot(timeout=max(0.1, deadline - time.monotonic()))
            last_snap = snap
            if int(snap["telemetry"]["step"]) >= int(target_step):
                return snap
        raise TimeoutError(f"Timed out waiting for step >= {target_step}; last={last_snap.get('telemetry', {}).get('step')}")

    def drain_latest_snapshot(self, timeout: float = 0.5, settle_s: float = 0.15) -> dict[str, Any]:
        if settle_s > 0.0:
            time.sleep(settle_s)
        latest: dict[str, Any] | None = None
        while True:
            try:
                msg = self.recv_json(timeout=0.02)
            except TimeoutError:
                break
            if isinstance(msg, dict) and msg.get("type") == "snapshot":
                latest = msg
        if latest is None:
            latest = self.recv_snapshot(timeout=timeout)
            while True:
                try:
                    msg = self.recv_json(timeout=0.02)
                except TimeoutError:
                    break
                if isinstance(msg, dict) and msg.get("type") == "snapshot":
                    latest = msg
        return latest

    def recv_error_or_snapshot(self, timeout: float = 2.0) -> list[dict[str, Any]]:
        msgs: list[dict[str, Any]] = []
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            try:
                msg = self.recv_json(timeout=min(0.4, max(0.05, deadline - time.monotonic())))
                msgs.append(msg)
                if isinstance(msg, dict) and msg.get("type") == "error":
                    return msgs
            except TimeoutError:
                break
        return msgs

    def measure_cadence(self, n_frames: int = 8, timeout: float = 6.0) -> dict[str, Any]:
        times: list[float] = []
        steps: list[int] = []
        deadline = time.monotonic() + timeout
        while len(times) < n_frames and time.monotonic() < deadline:
            snap = self.recv_snapshot(timeout=max(0.1, deadline - time.monotonic()))
            times.append(time.monotonic())
            steps.append(int(snap["telemetry"]["step"]))
        _check(len(times) >= 2, "Need at least 2 snapshots to measure cadence")
        dts = [times[i + 1] - times[i] for i in range(len(times) - 1)]
        total_t = max(1e-6, times[-1] - times[0])
        return {
            "frames": len(times),
            "steps": steps,
            "mean_hz": (len(times) - 1) / total_t,
            "min_dt": min(dts),
            "max_dt": max(dts),
            "step_deltas": [steps[i + 1] - steps[i] for i in range(len(steps) - 1)],
        }


CONTROL_PATTERNS: dict[str, re.Pattern[str]] = {
    "move_goal": re.compile(r"(move.?goal|relocate.?goal|\bgoal\b)", re.IGNORECASE),
    "flip_entity": re.compile(r"(flip|nutrient.*toxin|toxin.*nutrient|invert|polarity)", re.IGNORECASE),
    "drop_distractor": re.compile(r"(distractor|decoy)", re.IGNORECASE),
    "wc_ablation": re.compile(r"(wc\s*=?\s*0|working\s*context|wc_ablat|context\s*(off|zero|ablat))", re.IGNORECASE),
    "manifold_swap": re.compile(r"(manifold|geometry|swap.*frame|matched.*wrong|sp\(?2\)?|so\(?4\)?)", re.IGNORECASE),
    "elig_ablation": re.compile(r"(tau_?e|τ_?e|eligib)", re.IGNORECASE),
    "pause": re.compile(r"(\bpause\b)", re.IGNORECASE),
    "resume": re.compile(r"(\bresume\b|\bplay\b)", re.IGNORECASE),
    "pause_resume": re.compile(r"(\bpause\b|\bresume\b|\bplay\b)", re.IGNORECASE),
    "step": re.compile(r"(\bstep\b)", re.IGNORECASE),
    "reset": re.compile(r"(\breset\b)", re.IGNORECASE),
    "speed": re.compile(r"(\bspeed\b|\brate\b|1x|2x|4x|5x|8x|10x)", re.IGNORECASE),
}


class CDPBrowser:
    """Headless Chrome 158 + SwiftShader WebGL2 + CDP controller with aesthetic-agnostic DOM/canvas checks."""

    def __init__(self, width: int = 1600, height: int = 960, startup_timeout: float = 12.0) -> None:
        self.width = int(width)
        self.height = int(height)
        self.startup_timeout = float(startup_timeout)
        self.cdp_port = alloc_free_port()
        self.proc: subprocess.Popen[bytes] | None = None
        self.ws: Any = None
        self._tmp_ctx: Any = None
        self._udd: Path | None = None
        self._msg_id: int = 0

        self.console_errors: list[str] = []
        self.page_exceptions: list[str] = []
        self.failed_requests: list[dict[str, Any]] = []
        self.external_requests: list[str] = []
        self.local_responses: list[dict[str, Any]] = []
        self._ignored_favicon_404: bool = False
        self._ignored_favicon_console: bool = False

    def __enter__(self) -> "CDPBrowser":
        _check(Path(CHROME_PATH).is_file(), f"Chrome binary missing at {CHROME_PATH}")
        self._tmp_ctx = managed_temp_dir(prefix="d414_chrome_")
        self._udd = self._tmp_ctx.__enter__()
        cmd = [
            CHROME_PATH,
            "--headless=new",
            f"--remote-debugging-port={self.cdp_port}",
            "--remote-allow-origins=*",
            "--enable-webgl",
            "--use-gl=angle",
            "--use-angle=swiftshader",
            "--enable-unsafe-swiftshader",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-background-timer-throttling",
            "--disable-renderer-backgrounding",
            f"--user-data-dir={self._udd}",
            f"--window-size={self.width},{self.height}",
            "about:blank",
        ]
        self.proc = subprocess.Popen(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        ws_url = self._wait_for_cdp_ws()
        self.ws = ws_connect(ws_url, open_timeout=5.0, close_timeout=2.0, max_size=32 * 1024 * 1024)
        for domain in ("Runtime.enable", "Page.enable", "Network.enable", "Log.enable"):
            self.cdp(domain)
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        try:
            if self.ws is not None:
                try:
                    self.ws.close()
                except Exception:
                    pass
            if self.proc is not None and self.proc.poll() is None:
                try:
                    os.killpg(self.proc.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
                try:
                    self.proc.wait(timeout=3.0)
                except subprocess.TimeoutExpired:
                    try:
                        os.killpg(self.proc.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    self.proc.wait(timeout=2.0)
        finally:
            if self._tmp_ctx is not None:
                self._tmp_ctx.__exit__(exc_type, exc, tb)

    def _wait_for_cdp_ws(self) -> str:
        deadline = time.monotonic() + self.startup_timeout
        while time.monotonic() < deadline:
            if self.proc is not None and self.proc.poll() is not None:
                raise RuntimeError(f"Chrome exited early with rc={self.proc.returncode}")
            try:
                status, _, targets = http_get_json(f"http://127.0.0.1:{self.cdp_port}/json/list", timeout=1.0)
                if status == 200 and isinstance(targets, list):
                    for t in targets:
                        if t.get("type") == "page" and t.get("webSocketDebuggerUrl"):
                            return str(t["webSocketDebuggerUrl"])
            except Exception:
                pass
            time.sleep(0.1)
        raise TimeoutError(f"Chrome CDP endpoint did not start within {self.startup_timeout}s")

    def _handle_event(self, ev: dict[str, Any]) -> None:
        method = ev.get("method", "")
        params = ev.get("params", {})
        if method == "Runtime.consoleAPICalled":
            if params.get("type") == "error":
                args_txt = " ".join(str(a.get("value", a.get("description", ""))) for a in params.get("args", []))
                self.console_errors.append(args_txt)
        elif method == "Log.entryAdded":
            entry = params.get("entry", {})
            if entry.get("level") == "error":
                txt = str(entry.get("text", ""))
                entry_url = str(entry.get("url", ""))
                entry_path = urllib.parse.urlparse(entry_url).path if entry_url else ""
                is_fav_url = (entry_path == "/favicon.ico")
                is_fav_net = (
                    self._ignored_favicon_404
                    and not self._ignored_favicon_console
                    and entry.get("source") == "network"
                    and "404" in txt
                    and (is_fav_url or not entry_url)
                )
                if is_fav_url and "404" in txt:
                    self._ignored_favicon_console = True
                elif is_fav_net:
                    self._ignored_favicon_console = True
                else:
                    self.console_errors.append(txt)
        elif method == "Runtime.exceptionThrown":
            details = params.get("exceptionDetails", {})
            exc_obj = details.get("exception", {})
            self.page_exceptions.append(str(exc_obj.get("description") or details.get("text") or details))
        elif method == "Network.loadingFailed":
            if not params.get("canceled", False):
                self.failed_requests.append({"error": params.get("errorText"), "type": params.get("type")})
        elif method == "Network.responseReceived":
            resp = params.get("response", {})
            url = str(resp.get("url", ""))
            status = int(resp.get("status", 0))
            if url.startswith(("http://", "https://")):
                self.local_responses.append({"url": url, "status": status, "mime": resp.get("mimeType")})
                if status >= 400:
                    path = urllib.parse.urlparse(url).path
                    if status == 404 and path == "/favicon.ico":
                        self._ignored_favicon_404 = True
                    else:
                        self.failed_requests.append({"url": url, "status": status})
        elif method == "Network.requestWillBeSent":
            url = str(params.get("request", {}).get("url", ""))
            if url.startswith(("http://", "https://", "ws://", "wss://")):
                host = urllib.parse.urlparse(url).hostname or ""
                if host not in {"127.0.0.1", "localhost", "::1"}:
                    self.external_requests.append(url)

    def cdp(self, method: str, params: dict[str, Any] | None = None, timeout: float = 10.0) -> dict[str, Any]:
        self._msg_id += 1
        mid = self._msg_id
        payload = {"id": mid, "method": method, "params": params or {}}
        self.ws.send(json.dumps(payload))
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            raw = self.ws.recv(timeout=max(0.1, deadline - time.monotonic()))
            msg = json.loads(raw)
            if "id" in msg and msg["id"] == mid:
                if "error" in msg:
                    raise RuntimeError(f"CDP {method} error: {msg['error']}")
                return msg.get("result", {})
            self._handle_event(msg)
        raise TimeoutError(f"CDP {method} timed out")

    def drain_events(self, duration_s: float = 0.2) -> None:
        deadline = time.monotonic() + duration_s
        while time.monotonic() < deadline:
            try:
                raw = self.ws.recv(timeout=min(0.05, max(0.01, deadline - time.monotonic())))
                msg = json.loads(raw)
                if "method" in msg:
                    self._handle_event(msg)
            except TimeoutError:
                break

    def evaluate(self, expr: str, await_promise: bool = False) -> Any:
        res = self.cdp(
            "Runtime.evaluate",
            {"expression": expr, "returnByValue": True, "awaitPromise": await_promise},
        )
        if "exceptionDetails" in res:
            raise RuntimeError(f"JS eval exception: {res['exceptionDetails']}")
        return res.get("result", {}).get("value")

    def navigate(self, url: str, settle_s: float = 1.2) -> None:
        self.cdp("Page.navigate", {"url": url})
        deadline = time.monotonic() + 10.0
        while time.monotonic() < deadline:
            ready = self.evaluate("document.readyState")
            if ready == "complete":
                break
            time.sleep(0.1)
        self.drain_events(settle_s)

    def set_viewport(self, width: int, height: int, settle_s: float = 0.4) -> None:
        self.width = int(width)
        self.height = int(height)
        self.cdp(
            "Emulation.setDeviceMetricsOverride",
            {"width": self.width, "height": self.height, "deviceScaleFactor": 1, "mobile": False},
        )
        self.drain_events(settle_s)

    def block_external_urls(self) -> None:
        self.cdp("Network.setBlockedURLs", {"urls": ["*://fonts.googleapis.com/*", "*://cdn.jsdelivr.net/*", "*://unpkg.com/*", "*://cdnjs.cloudflare.com/*"]})

    def capture_png_bytes(self) -> bytes:
        res = self.cdp("Page.captureScreenshot", {"format": "png"})
        return base64.b64decode(res["data"])

    def capture_rgb(self, save_path: Path | None = None) -> np.ndarray:
        raw = self.capture_png_bytes()
        if save_path is not None:
            save_path.parent.mkdir(parents=True, exist_ok=True)
            save_path.write_bytes(raw)
        img = Image.open(io.BytesIO(raw)).convert("RGB")
        return np.asarray(img)

    def get_layout_metrics(self) -> dict[str, float]:
        metrics = self.evaluate(
            "({innerWidth: window.innerWidth, innerHeight: window.innerHeight, "
            "scrollWidth: document.documentElement.scrollWidth, "
            "scrollHeight: document.documentElement.scrollHeight})"
        )
        return {k: float(v) for k, v in metrics.items()}

    def discover_canvases(self) -> list[dict[str, Any]]:
        js = """
        (() => {
            const out = [];
            const list = document.querySelectorAll('canvas');
            for (let idx = 0; idx < list.length; idx++) {
                const cv = list[idx];
                const r = cv.getBoundingClientRect();
                const cs = getComputedStyle(cv);
                if (cs.display === 'none' || cs.visibility === 'hidden' || r.width < 10 || r.height < 10) continue;
                let has2d = false;
                let hasGL2 = false;
                try { has2d = !!cv.getContext('2d'); } catch (e) {}
                try { hasGL2 = !!cv.getContext('webgl2'); } catch (e) {}
                out.push({
                    idx: idx,
                    id: cv.id || '',
                    width: cv.width,
                    height: cv.height,
                    rect: {left: r.left, top: r.top, width: r.width, height: r.height},
                    has2d: has2d,
                    hasGL2: hasGL2,
                });
            }
            return out;
        })()
        """
        return list(self.evaluate(js) or [])

    def crop_canvas(self, rgb: np.ndarray, canvas_info: dict[str, Any], metrics: dict[str, float]) -> np.ndarray:
        img_h, img_w = rgb.shape[0], rgb.shape[1]
        sx = img_w / max(1.0, metrics["innerWidth"])
        sy = img_h / max(1.0, metrics["innerHeight"])
        r = canvas_info["rect"]
        x0 = max(0, min(img_w - 1, int(round(r["left"] * sx))))
        y0 = max(0, min(img_h - 1, int(round(r["top"] * sy))))
        x1 = max(x0 + 1, min(img_w, int(round((r["left"] + r["width"]) * sx))))
        y1 = max(y0 + 1, min(img_h, int(round((r["top"] + r["height"]) * sy))))
        return rgb[y0:y1, x0:x1]

    def measure_raf_fps(self, duration_ms: int = 500) -> float:
        js = f"""
        new Promise((resolve) => {{
            let frames = 0;
            const start = performance.now();
            function tick(now) {{
                frames += 1;
                if (now - start >= {int(duration_ms)}) {{
                    resolve(frames * 1000.0 / Math.max(1.0, now - start));
                }} else {{
                    requestAnimationFrame(tick);
                }}
            }}
            requestAnimationFrame(tick);
        }})
        """
        return float(self.evaluate(js, await_promise=True))

    def discover_controls(self) -> dict[str, list[dict[str, Any]]]:
        js = """
        (() => {
            const els = document.querySelectorAll(
                'button, [role="button"], input[type="button"], input[type="checkbox"], input[type="range"], select, [data-cmd], [data-intervention]'
            );
            const items = [];
            for (let i = 0; i < els.length; i++) {
                const el = els[i];
                const r = el.getBoundingClientRect();
                const cs = getComputedStyle(el);
                if (cs.display === 'none' || cs.visibility === 'hidden' || r.width <= 0 || r.height <= 0) continue;
                const labelText = el.labels && el.labels.length ? Array.from(el.labels).map(l => l.innerText).join(' ') : '';
                const text = [
                    el.innerText || '',
                    el.value || '',
                    el.getAttribute('aria-label') || '',
                    el.getAttribute('title') || '',
                    el.getAttribute('data-cmd') || '',
                    el.getAttribute('data-intervention') || '',
                    el.id || '',
                    labelText,
                ].join(' ').trim();
                items.push({
                    index: i,
                    tag: el.tagName.toLowerCase(),
                    type: el.getAttribute('type') || '',
                    text: text,
                    dataCmd: el.getAttribute('data-cmd') || '',
                    dataIntervention: el.getAttribute('data-intervention') || '',
                    ariaPressed: el.getAttribute('aria-pressed'),
                    checked: !!el.checked,
                    disabled: !!el.disabled,
                    rect: {left: r.left, top: r.top, width: r.width, height: r.height},
                });
            }
            return items;
        })()
        """
        items = list(self.evaluate(js) or [])
        matched: dict[str, list[dict[str, Any]]] = {k: [] for k in CONTROL_PATTERNS}
        cmd_exact: dict[str, str] = {
            "move_goal": "move_goal",
            "flip_entity": "flip_entity",
            "drop_distractor": "drop_distractor",
            "set_wc_ablation": "wc_ablation",
            "set_manifold_mode": "manifold_swap",
            "set_elig_ablation": "elig_ablation",
            "pause": "pause",
            "resume": "resume",
            "step": "step",
            "reset": "reset",
            "set_speed": "speed",
        }
        for item in items:
            dc = item.get("dataCmd", "")
            if dc in cmd_exact:
                k = cmd_exact[dc]
                matched[k].append(item)
                if k in ("pause", "resume"):
                    matched["pause_resume"].append(item)
                continue
            txt = item.get("text", "")
            for key, pat in CONTROL_PATTERNS.items():
                if pat.search(txt):
                    matched[key].append(item)
        return matched

    def click_point(self, x: float, y: float, shift: bool = False) -> None:
        mods = 8 if shift else 0
        self.cdp("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": float(x), "y": float(y), "modifiers": mods})
        self.cdp("Input.dispatchMouseEvent", {"type": "mousePressed", "x": float(x), "y": float(y), "button": "left", "clickCount": 1, "modifiers": mods})
        self.cdp("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": float(x), "y": float(y), "button": "left", "clickCount": 1, "modifiers": mods})
        self.drain_events(0.15)

    def drag_canvas(self, canvas_info: dict[str, Any], dx: float = 120.0, dy: float = -60.0) -> None:
        r = canvas_info["rect"]
        cx = r["left"] + r["width"] * 0.5
        cy = r["top"] + r["height"] * 0.5
        self.cdp("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": cx, "y": cy})
        self.cdp("Input.dispatchMouseEvent", {"type": "mousePressed", "x": cx, "y": cy, "button": "left", "clickCount": 1})
        for step in range(1, 6):
            frac = step / 5.0
            self.cdp("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": cx + dx * frac, "y": cy + dy * frac, "button": "left"})
            time.sleep(0.02)
        self.cdp("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": cx + dx, "y": cy + dy, "button": "left", "clickCount": 1})
        self.drain_events(0.15)

    def click_control(self, control_key: str, settle_s: float = 0.25) -> dict[str, Any]:
        controls = self.discover_controls()
        cands = controls.get(control_key, [])
        if not cands and control_key in ("pause", "resume"):
            cands = controls.get("pause_resume", [])
        _check(len(cands) > 0, f"Could not discover UI control for {control_key!r}")
        enabled_cands = [c for c in cands if not c.get("disabled")]
        target = enabled_cands[0] if enabled_cands else cands[0]
        idx = int(target["index"])
        rect = self.evaluate(
            f"""
            (() => {{
                const els = document.querySelectorAll(
                    'button, [role="button"], input[type="button"], input[type="checkbox"], input[type="range"], select, [data-cmd], [data-intervention]'
                );
                const el = els[{idx}];
                el.scrollIntoView({{block: 'center', inline: 'center'}});
                const r = el.getBoundingClientRect();
                return {{left: r.left, top: r.top, width: r.width, height: r.height}};
            }})()
            """
        )
        self.click_point(rect["left"] + rect["width"] * 0.5, rect["top"] + rect["height"] * 0.5)
        self.drain_events(settle_s)
        return target

    def get_speed_bounds(self) -> tuple[float, float]:
        controls = self.discover_controls()
        cands = controls.get("speed", [])
        _check(len(cands) > 0, "Could not discover UI speed control")
        target = cands[0]
        if target["tag"] in {"input", "select"}:
            idx = int(target["index"])
            bounds = self.evaluate(
                f"""
                (() => {{
                    const els = document.querySelectorAll(
                        'button, [role="button"], input[type="button"], input[type="checkbox"], input[type="range"], select, [data-cmd], [data-intervention]'
                    );
                    const el = els[{idx}];
                    if (el.tagName.toLowerCase() === 'select') {{
                        const vals = Array.from(el.options).map(o => parseFloat(o.value)).filter(v => Number.isFinite(v));
                        return vals.length ? [Math.min(...vals), Math.max(...vals)] : [0.5, 8.0];
                    }}
                    const mn = parseFloat(el.min);
                    const mx = parseFloat(el.max);
                    return [Number.isFinite(mn) ? mn : 0.1, Number.isFinite(mx) ? mx : 8.0];
                }})()
                """
            )
            return float(bounds[0]), float(bounds[1])
        vals: list[float] = []
        for c in cands:
            m = re.search(r"(\d+(?:\.\d+)?)\s*x", c.get("text", ""), re.IGNORECASE)
            if m:
                vals.append(float(m.group(1)))
        if vals:
            return min(vals), max(vals)
        return 1.0, 8.0

    def set_speed_control(self, speed_val: float, settle_s: float = 0.25) -> None:
        controls = self.discover_controls()
        cands = controls.get("speed", [])
        _check(len(cands) > 0, "Could not discover UI speed control")
        target = cands[0]
        if target["tag"] in {"input", "select"}:
            idx = int(target["index"])
            self.evaluate(
                f"""
                (() => {{
                    const els = document.querySelectorAll(
                        'button, [role="button"], input[type="button"], input[type="checkbox"], input[type="range"], select, [data-cmd], [data-intervention]'
                    );
                    const el = els[{idx}];
                    const req = {float(speed_val)};
                    if (el.tagName.toLowerCase() === 'select') {{
                        let bestOpt = null;
                        let bestDiff = Infinity;
                        for (const opt of el.options) {{
                            const ov = parseFloat(opt.value);
                            if (Number.isFinite(ov)) {{
                                const d = Math.abs(ov - req);
                                if (d < bestDiff) {{
                                    bestDiff = d;
                                    bestOpt = opt.value;
                                }}
                            }}
                        }}
                        el.value = bestOpt !== null ? bestOpt : String(req);
                    }} else {{
                        const mn = parseFloat(el.min);
                        const mx = parseFloat(el.max);
                        let clamped = req;
                        if (Number.isFinite(mn)) clamped = Math.max(mn, clamped);
                        if (Number.isFinite(mx)) clamped = Math.min(mx, clamped);
                        el.value = String(clamped);
                    }}
                    el.dispatchEvent(new Event('input', {{bubbles: true}}));
                    el.dispatchEvent(new Event('change', {{bubbles: true}}));
                }})()
                """
            )
            self.drain_events(settle_s)
        else:
            desired = f"{int(speed_val)}x" if float(speed_val).is_integer() else f"{speed_val}x"
            chosen = cands[0]
            for c in cands:
                if desired.lower() in c["text"].lower():
                    chosen = c
                    break
            r = chosen["rect"]
            self.click_point(r["left"] + r["width"] * 0.5, r["top"] + r["height"] * 0.5)
            self.drain_events(settle_s)

    def read_body_text(self) -> str:
        return str(self.evaluate("document.body ? document.body.innerText : ''") or "")

    def assert_clean_session(self) -> None:
        _check(len(self.console_errors) == 0, f"Console errors observed: {self.console_errors}")
        _check(len(self.page_exceptions) == 0, f"Page exceptions observed: {self.page_exceptions}")
        _check(len(self.failed_requests) == 0, f"Failed HTTP requests observed: {self.failed_requests}")
        _check(len(self.external_requests) == 0, f"External CDN/non-local requests observed: {self.external_requests}")


@dataclasses.dataclass(frozen=True)
class TestCaseSpec:
    test_id: str
    tier: int
    feature: str
    name: str
    milestones: tuple[str, ...]
    require_chrome: bool
    fn: Callable[[dict[str, Any]], None]


@dataclasses.dataclass
class TestResult:
    test_id: str
    tier: int
    feature: str
    name: str
    status: str  # PASS | FAIL | SKIP_NOT_BUILT | ERROR
    duration_s: float
    message: str = ""
    missing_files: list[str] = dataclasses.field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return dataclasses.asdict(self)


def execute_test_spec(spec: TestCaseSpec, ctx: dict[str, Any]) -> TestResult:
    t0 = time.monotonic()
    try:
        if spec.milestones or spec.require_chrome:
            require_milestones(spec.milestones, require_chrome=spec.require_chrome)
        spec.fn(ctx)
        return TestResult(
            test_id=spec.test_id,
            tier=spec.tier,
            feature=spec.feature,
            name=spec.name,
            status="PASS",
            duration_s=round(time.monotonic() - t0, 4),
        )
    except SkipNotBuilt as sk:
        return TestResult(
            test_id=spec.test_id,
            tier=spec.tier,
            feature=spec.feature,
            name=spec.name,
            status="SKIP_NOT_BUILT",
            duration_s=round(time.monotonic() - t0, 4),
            message=sk.reason,
            missing_files=sk.missing_files,
        )
    except E2ECheckError as chk:
        return TestResult(
            test_id=spec.test_id,
            tier=spec.tier,
            feature=spec.feature,
            name=spec.name,
            status="FAIL",
            duration_s=round(time.monotonic() - t0, 4),
            message=str(chk),
        )
    except Exception as exc:
        return TestResult(
            test_id=spec.test_id,
            tier=spec.tier,
            feature=spec.feature,
            name=spec.name,
            status="ERROR",
            duration_s=round(time.monotonic() - t0, 4),
            message=f"{type(exc).__name__}: {exc}",
        )
