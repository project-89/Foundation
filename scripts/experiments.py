"""Read-only discovery across the tracked experiment tree, using only Git and Python."""

import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = "experiments/registry.json"
MANIFESTS = "experiments/lm_core/research_manifests/"
INDEX_FILES = {REGISTRY, "experiments/README.md"}


def normalized(term):
    """Accept the same identifier in a paper (EXP-LP-099) or filename (exp_lp099)."""
    return re.sub(r"[\W_]+", "", term.casefold())


def targets(registry):
    required = set(registry["authority"].values()) | INDEX_FILES
    for track in registry["tracks"]:
        required.update(track["read"])
        required.update(track.get("aliases", {}).values())
    return required


def index(registry, paths):
    tracks = registry["tracks"]
    if len({t["id"] for t in tracks}) != len(tracks) or len({t["root"] for t in tracks}) != len(tracks):
        raise ValueError("duplicate experiment track ID or root")
    if missing := sorted(targets(registry) - paths):
        raise ValueError(f"untracked registry target: {missing[0]}")
    groups = {t["id"]: [] for t in tracks}
    specific_first = sorted(tracks, key=lambda t: -len(t["root"]))
    for path in sorted(paths - INDEX_FILES):
        if not path.startswith("experiments/"):
            continue
        for track in specific_first:
            if path == track["root"] or path.startswith(track["root"] + "/"):
                groups[track["id"]].append(path)
                break
        else:
            raise ValueError(f"unmapped experiment path: {path}")
    for name, files in groups.items():
        if not files:
            raise ValueError(f"empty track: {name}")
    return groups


def search(root, tracks, groups, query):
    """Return references to source lines. Never execute a stored command or infer a verdict."""
    needle = normalized(query)
    if not needle:
        raise ValueError("supply a search term with letters or digits")
    hits = []
    seen_docs = set()
    for track in tracks:
        name = track["id"]
        aliases = {path: key for key, path in track.get("aliases", {}).items()}
        for path in track["read"]:
            if not path.endswith(".md") or path in seen_docs:
                continue
            seen_docs.add(path)
            with (root / path).open(encoding="utf-8") as doc:
                lines = [n for n, line in enumerate(doc, 1)
                         if "scripts/experiments.py" not in line and needle in normalized(line)]
            if lines:
                hits.append({"kind": "guide", "path": path, "lines": lines[:5], "matched_lines": len(lines)})
        for path in groups[name]:
            entry = {"track": name, "path": path, "kind": "file"}
            if path.startswith(MANIFESTS) and path.endswith(".json"):
                record = json.loads((root / path).read_text(encoding="utf-8"))
                entry.update(kind="manifest", display_id=record["display_id"],
                             question=record["question"], claim_id=record["claim"]["claim_id"])
            if path in aliases:
                entry["experiment_id"] = aliases[path]
            if any(needle in normalized(v) for k, v in entry.items() if k not in {"kind", "track"}):
                hits.append(entry)
    # Surface primary source pointers before potentially thousands of individual artifacts.
    priority = {"guide": 0, "manifest": 1, "file": 2}
    return sorted(hits, key=lambda h: (priority[h["kind"]], not h["path"].endswith(".py"), h["path"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--track", help="select one registry track by ID")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--search", help="search paths, guide lines and manifest questions or IDs")
    mode.add_argument("--files", action="store_true", help="list tracked files in the selected tracks")
    mode.add_argument("--check", action="store_true", help="verify registry links and track coverage")
    parser.add_argument("--limit", type=int, default=20, help="maximum matches, 0 for all")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("--limit must be nonnegative")
    data = json.loads((ROOT / REGISTRY).read_text(encoding="utf-8"))
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    paths = set(files) - {""}
    groups = index(data, paths)
    selected = [t for t in data["tracks"] if args.track is None or t["id"] == args.track]
    if not selected:
        parser.error(f"unknown track: {args.track}")
    report = {"scope": data["scope"], "authority": data["authority"],
              "tracks": [dict(t, tracked_files=len(groups[t["id"]])) for t in selected]}
    if args.check:
        for path in sorted(targets(data)):
            if not (ROOT / path).is_file():
                raise ValueError(f"missing registry target: {path}")
        report = {"coverage": "ok", "tracks": len(groups), "tracked_files": sum(map(len, groups.values()))}
    elif args.files or args.search is not None:
        if args.files:
            hits = [{"track": t["id"], "path": p} for t in selected for p in groups[t["id"]]]
        else:
            hits = search(ROOT, selected, groups, args.search)
        report = {"scope": data["scope"], "total": len(hits), "matches": hits[:args.limit or None]}
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, ValueError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Discovery failed: {error}") from error
