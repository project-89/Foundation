"""Offline checks for the public guides and research navigation."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def check_guides(root):
    paths = set(subprocess.check_output(
        ["git", "ls-files", "-z"], cwd=root, text=True).split("\0")) - {""}
    targets = paths | {p.as_posix() for f in paths for p in Path(f).parents}
    policy = json.loads((root / "program/policy.json").read_bytes())["certification"]
    guides = set(policy["guides"]) | {p for p in paths if p.startswith("docs/guides/") and p.endswith(".md")}
    for name in sorted(guides):
        if name not in paths or (root / name).is_symlink():
            raise ValueError(f"missing or symbolic guide: {name}")
        body = (root / name).read_text(encoding="utf-8")
        if re.search(r"file://|/(?:Users|home)/[^/\s]+/|[A-Za-z]:\\Users\\", body):
            raise ValueError(f"workstation path in {name}")
        for raw in re.findall(r"\]\(([^\s)]+)\)", body):
            link = urlsplit(raw)
            if link.scheme or link.netloc or not link.path:
                continue
            target = os.path.normpath(Path(name).parent / unquote(link.path))
            if target not in targets or not (root / target).exists():
                raise ValueError(f"broken link: {name} -> {raw}")
    registry = (root / "generated/registry.yaml").read_text(encoding="utf-8")
    kinds = re.findall(r"^    kind: (\S+)$", registry, re.M)
    total = int(re.search(r"^node_count: (\d+)$", registry, re.M)[1])
    if not total or len(kinds) != total or set(kinds) - {"proven", "assumed"}:
        raise ValueError("registry inventory is inconsistent")
    readme = (root / "README.md").read_text(encoding="utf-8")
    for label, count in (("machine-checked proofs", kinds.count("proven")), ("entries", total)):
        for number in re.findall(r"\b([0-9][0-9,]*) " + label + r"\b", readme):
            if int(number.replace(",", "")) != count:
                raise ValueError(f"README {label} count disagrees with registry ({count})")
    print(f"{len(guides)} guides, {total} registry entries, {kinds.count('proven')} proofs")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=("documentation", "organization"))
    args = parser.parse_args()
    check_guides(ROOT)
    subprocess.run([sys.executable, "-I", "-S", "scripts/experiments.py", "--check"],
                   cwd=ROOT, check=True)
    patterns = ["test_research_map.py"]
    if args.profile == "organization":
        patterns += ["test_experiment_discovery.py", "test_verify_tracks.py"]
    for pattern in patterns:
        subprocess.run([sys.executable, "-I", "-B", "-m", "unittest", "discover",
                        "-s", "tests", "-p", pattern], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
