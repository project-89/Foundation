#!/usr/bin/env python3
"""
Darkfield Particle-Life Microscopy Observatory Server (`preview_server.py`).

Serves the WebGL2 Darkfield Particle-Life UI (`5,600` GPU particles, ping-pong
afterglow trails, iridescent double-ring amoeba membrane, dark-cored toxin
cavities, glowing spore colonies) alongside the high-contrast 3D Coupled-Oscillator
Brain — strictly read-only over `d414`'s vendored Three.js & `brain3d.js`, and
capable of driving `d414`, `d418` (when available), or any `.jsonl` replay log.
"""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

import argparse
from pathlib import Path
from fastapi.staticfiles import StaticFiles
import uvicorn

_THIS_DIR = Path(__file__).resolve().parent
_STUDIES_DIR = _THIS_DIR.parent
_D414_DIR = _STUDIES_DIR / "d414_resonant_amoeba_observatory"
_D418_DIR = _STUDIES_DIR / "d418_living_amoeba_learning"
_DARKFIELD_WEB = _THIS_DIR / "web"
_D414_WEB = _D414_DIR / "web"

if str(_D414_DIR) not in sys.path:
    sys.path.insert(0, str(_D414_DIR))

from server import create_app as create_d414_app  # noqa: E402


def build_darkfield_app(
    organism: str = "d414",
    seed: int = 14101,
    fps: float = 15.0,
    replay_path: str | None = None,
    start_paused: bool = False,
):
    adapter = None
    if organism == "d418":
        if str(_D418_DIR) not in sys.path:
            sys.path.insert(0, str(_D418_DIR))
        from d418_observatory import D418ObservatoryAdapter  # noqa: E402
        adapter = D418ObservatoryAdapter(seed=seed)

    app = create_d414_app(
        seed=seed,
        fps=fps,
        replay_path=replay_path,
        start_paused=start_paused,
        adapter=adapter,
    )
    # Replace the default `/` static mount cleanly with Darkfield UI + read-only Three.js/brain3d mounts
    app.router.routes = [r for r in app.router.routes if getattr(r, "name", None) != "web"]
    app.mount("/vendor", StaticFiles(directory=str(_D414_WEB / "vendor")), name="vendor")
    app.mount("/shared", StaticFiles(directory=str(_D414_WEB)), name="shared")
    app.mount("/", StaticFiles(directory=str(_DARKFIELD_WEB), html=True), name="darkfield_web")
    return app


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Darkfield Particle-Life Microscopy Observatory")
    parser.add_argument("--organism", choices=("d414", "d418"), default="d414")
    parser.add_argument("--host", type=str, default="127.0.0.1")
    parser.add_argument("--port", type=int, default=18419)
    parser.add_argument("--seed", type=int, default=14101)
    parser.add_argument("--fps", type=float, default=15.0)
    parser.add_argument("--replay", type=str, default=None)
    parser.add_argument("--paused", action="store_true")
    args = parser.parse_args(argv)
    app = build_darkfield_app(
        organism=args.organism,
        seed=args.seed,
        fps=args.fps,
        replay_path=args.replay,
        start_paused=args.paused,
    )
    uvicorn.run(app, host=args.host, port=args.port, workers=1, log_level="warning")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
