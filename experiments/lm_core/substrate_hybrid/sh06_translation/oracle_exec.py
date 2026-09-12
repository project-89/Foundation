"""Exec-only boundary: record Lake's import order, reject owner shadowing."""
import hashlib
import json
import os
from pathlib import Path
import sys


def main():
    lean, root, out = map(Path, sys.argv[1:])
    if not (sys.flags.isolated and sys.flags.dont_write_bytecode):
        raise RuntimeError("isolated no-bytecode Python required")
    if root != Path.cwd().resolve() or not lean.is_absolute():
        raise RuntimeError("wrong execution root")
    if hashlib.sha256(lean.read_bytes()).hexdigest() != (
        "1b370cfcbf44e80d1b004ab1b1ab9a4c73951f9f7c242140bcff9bc577576554"
    ):
        raise RuntimeError("wrong Lean executable")
    # Lean appends its toolchain lib/lean to LEAN_PATH. Preserve the original
    # string as well as resolution against the exact child cwd.
    original = os.environ.get("LEAN_PATH", "")
    paths = [Path(item).resolve() for item in original.split(os.pathsep) if item]
    paths.append(lean.parent.parent / "lib/lean")
    owners = []
    for name in ("ExecutableAssociationKernel", "ExecutableAssociationController"):
        suffix = Path("Foundation/Rung0_Substrate") / (name + ".olean")
        expected = root / ".lake/build/lib/lean" / suffix
        hits = [path / suffix for path in paths if (path / suffix).exists()]
        if not hits or any(path != expected or path.is_symlink() for path in hits):
            raise RuntimeError("missing or shadowed owner import")
        owners.append({"path": str(expected), "bytes": expected.stat().st_size,
                       "sha256": hashlib.sha256(expected.read_bytes()).hexdigest()})
    record = {"cwd": str(root), "lean_path": original,
              "ordered_search_path": list(map(str, paths)), "owners": owners,
              "environment": {key: os.environ.get(key) for key in
                              ("LEAN_SRC_PATH", "LEAN_SYSROOT", "LAKE_HOME", "ELAN_HOME", "PATH")}}
    target = out / "oracle-import-environment.json"
    with target.open("xb") as stream:
        stream.write((json.dumps(record, indent=2, sort_keys=True) + "\n").encode())
    target.chmod(0o444)
    os.execv(str(lean), [str(lean), "--run", str(root /
             "experiments/lm_core/substrate_hybrid/sh06_translation/Oracle.lean"), str(out)])


if __name__ == "__main__":
    main()
