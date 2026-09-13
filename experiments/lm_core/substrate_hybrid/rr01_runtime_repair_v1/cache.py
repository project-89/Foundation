"""Closed, retrospectively authenticated Foundation cache supplement.

Only the registered formal command uses real donor artifacts. Engineering
qualification uses synthetic fixtures. No build, download, overwrite, metadata
repair, canonical-cache mutation, or physical-copy fallback is provided here.
"""
import ctypes
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess

MODULES = (
    "BoundedLocalAssociationLearning", "ObservedSuccessorAssociationLearning",
    "BoundedSuccessorActuation", "FiniteSuccessorTrajectories",
    "DelayedSuccessorEligibility", "SuccessorTrajectoryPushforward",
    "RewardGatedSuccessorCredit", "RewardCreditControls", "RewardCreditAlignment",
    "RepeatedAssociationAdmission", "ExecutableAssociationKernel",
)
CONTROLS = ("lean-toolchain", "lake-manifest.json", "lakefile.toml")
BUILD_TREE = "7301d9949e4f5d0e0e27113667f40c5f21cef521"
DONOR_RUN = "20260913T043723Z-6a47ad6d-check-rr01-conditional-r-32f3c37d"
DONOR_WORK = "lmw2-5548f4d9331feeddb5b125c76a47ad6d"
DONOR_ROOT = Path("/private/var/folders/bd/gbspsd8d20s2gn96lh9jl_2m0000gn/T/foundation-research-runs") / DONOR_RUN / "worktree"
EXPECTED_KEY = "foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9"
TOOLCHAIN_ROOT = Path("/Users/parzival/.elan/toolchains/leanprover--lean4---v4.31.0-rc1")
TOOLCHAIN_FILES = sorted(["bin/lean", "bin/lake"] + ["lib/lean/" + name for name in (
    "libInit_shared.dylib", "libLake_shared.dylib", "libleanshared.dylib",
    "libleanshared_1.dylib", "libleanshared_2.dylib")])
LAKE = str(TOOLCHAIN_ROOT / "bin/lake")
LEAN = str(TOOLCHAIN_ROOT / "bin/lean")
PREFLIGHT = [LAKE, "--rehash", "--no-build", "--no-cache", "build",
             "Foundation.Rung0_Substrate.ExecutableAssociationKernel"]


def artifact_paths():
    paths = []
    for module in MODULES:
        base = "Foundation/Rung0_Substrate/" + module
        paths += [".lake/build/lib/lean/" + base + ext
                  for ext in (".olean", ".olean.hash", ".ilean", ".ilean.hash", ".trace")]
        paths += [".lake/build/ir/" + base + ext for ext in (".c", ".c.hash")]
    return sorted(paths)


def pairs(pairs_list):
    out = {}
    for key, value in pairs_list:
        if key in out:
            raise ValueError(f"duplicate manifest key: {key}")
        out[key] = value
    return out


def safe_path(root, relative, *, missing=False):
    parts = PurePosixPath(relative).parts
    if (not parts or relative != "/".join(parts) or relative.startswith("/")
            or any(part in (".", "..") for part in parts)):
        raise ValueError("noncanonical or escaping relative cache path")
    root = Path(root)
    if root.is_symlink() or root.resolve() != root:
        raise ValueError("cache root must be canonical and unlinked")
    path = root
    for index, part in enumerate(parts):
        path /= part
        try:
            mode = path.lstat().st_mode
        except FileNotFoundError:
            if missing:
                continue
            raise
        expected = stat.S_ISREG if index == len(parts) - 1 else stat.S_ISDIR
        if not expected(mode):
            raise ValueError(f"linked or nonregular cache path: {path}")
    return path


def identity(root, relative):
    path = safe_path(root, relative)
    with path.open("rb") as handle:
        before = os.fstat(handle.fileno())
        if before.st_nlink != 1:
            raise ValueError("multiply-linked artifact violates isolated cache custody")
        digest = hashlib.file_digest(handle, "sha256").hexdigest()
        after = os.fstat(handle.fileno())
    current = path.lstat()
    signature = lambda item: (item.st_dev, item.st_ino, item.st_nlink, item.st_size, item.st_mtime_ns, item.st_ctime_ns)
    if signature(before) != signature(after) or signature(after) != signature(current):
        raise ValueError("cache artifact changed during authentication")
    return {"path": relative, "bytes": before.st_size, "sha256": digest}


def validate_inventory(inventory, expected):
    if not isinstance(inventory, list) or len(inventory) != len(expected):
        raise ValueError("incomplete or oversized cache inventory")
    found = []
    for row in inventory:
        if (not isinstance(row, dict) or set(row) != {"path", "bytes", "sha256"}
                or type(row["bytes"]) is not int or row["bytes"] <= 0
                or not isinstance(row["sha256"], str)
                or not re.fullmatch("[0-9a-f]{64}", row["sha256"])):
            raise ValueError("invalid cache file identity")
        found.append(row["path"])
    if found != sorted(expected) or len(set(found)) != len(found):
        raise ValueError("duplicate, unexpected, or noncanonical cache inventory")


def authenticate(root, inventory):
    for row in inventory:
        if identity(root, row["path"]) != row:
            raise ValueError(f"cache identity mismatch: {row['path']}")


def clone_one(source, destination):
    libc = ctypes.CDLL("/usr/lib/libSystem.B.dylib", use_errno=True)
    clonefile = libc.clonefile
    clonefile.argtypes = (ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int)
    clonefile.restype = ctypes.c_int
    if clonefile(os.fsencode(source), os.fsencode(destination), 0) != 0:
        error = ctypes.get_errno()
        raise OSError(error, os.strerror(error), str(destination))


def restore_files(source, target, inventory, expected, *, clone=clone_one, checkpoint=lambda: None):
    """Authenticate the entire cohort and all conflicts before the first clone."""
    validate_inventory(inventory, expected)
    authenticate(source, inventory)
    missing = []
    for row in inventory:
        checkpoint()
        path = safe_path(target, row["path"], missing=True)
        if path.exists():
            if identity(target, row["path"]) != row:
                raise ValueError(f"conflicting target artifact: {row['path']}")
        else:
            missing.append(row)
    for row in missing:
        checkpoint()
        # Revalidate immediately before and after cloning. This is trusted local
        # custody, not protection from a hostile concurrent filesystem writer.
        if identity(source, row["path"]) != row:
            raise ValueError("donor mutation before clone")
        destination = safe_path(target, row["path"], missing=True)
        destination.parent.mkdir(parents=True, exist_ok=True)
        safe_path(target, row["path"], missing=True)
        clone(source / row["path"], destination)
        if identity(target, row["path"]) != row:
            raise ValueError("cloned artifact authentication failed")
    authenticate(target, inventory)
    return {"authenticated_files": len(inventory), "cloned_files": len(missing),
            "logical_bytes": sum(row["bytes"] for row in inventory)}


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True, timeout=10).strip()


def read_manifest():
    raw = Path(__file__).with_name("cache_manifest.json").read_bytes()
    return json.loads(raw, object_pairs_hook=pairs), raw


def restore_supplement(root, budget):
    root = Path(root)
    # Refuse author/canonical caches; the native broker prepares and verifies
    # the isolated COW .lake before opening the registered formal command.
    if (root != root.resolve() or root.name != "worktree"
            or root.parent.parent != DONOR_ROOT.parent.parent or root == DONOR_ROOT
            or not re.fullmatch(r"[0-9]{8}T[0-9]{6}Z-[a-z0-9-]+", root.parent.name)
            or not (root / ".git").is_file() or (root / ".git").is_symlink()):
        raise ValueError("supplement is restricted to a distinct broker run worktree")
    manifest, raw = read_manifest()
    if set(manifest) != {"schema_version", "capture", "donor", "foundation_tree", "sources", "controls", "artifacts", "mathlib_marker", "historical_receipts", "discrepancy", "toolchain"}:
        raise ValueError("unknown supplement manifest schema")
    if (manifest["schema_version"] != 1 or manifest["capture"] != "retrospectively_authenticated_not_originally_sealed"
            or manifest["donor"] != str(DONOR_ROOT) or manifest["foundation_tree"] != BUILD_TREE):
        raise ValueError("wrong donor cohort or provenance")
    validate_inventory(manifest["sources"], sorted("Foundation/Rung0_Substrate/" + name + ".lean" for name in MODULES))
    validate_inventory(manifest["controls"], sorted(CONTROLS))
    validate_inventory(manifest["artifacts"], artifact_paths())
    validate_inventory(manifest["toolchain"], TOOLCHAIN_FILES)
    if any(key.startswith(("LEAN_", "LAKE_", "DYLD_")) or key == "ELAN_TOOLCHAIN" for key in os.environ):
        raise ValueError("unexpected toolchain/loader environment override")
    authenticate(TOOLCHAIN_ROOT, manifest["toolchain"])
    marker = ".lake/foundation-cache/" + EXPECTED_KEY + ".json"
    validate_inventory(manifest["mathlib_marker"], [marker])
    common = Path(git(root, "rev-parse", "--git-common-dir")).resolve()
    receipt_base = "foundation-coordination-v1/research-runtime-v1/runs/" + DONOR_WORK + "/" + DONOR_RUN + "/"
    validate_inventory(manifest["historical_receipts"], [receipt_base + "receipt.json", receipt_base + "stdout.txt"])
    authenticate(common, manifest["historical_receipts"])
    for repo in (DONOR_ROOT, root):
        budget.check()
        if git(repo, "rev-parse", "HEAD:Foundation") != BUILD_TREE:
            raise ValueError("Foundation source tree drift")
        if git(repo, "status", "--porcelain", "--untracked-files=all", "--", "Foundation", *CONTROLS):
            raise ValueError("dirty Foundation source/build controls")
        authenticate(repo, manifest["controls"] + manifest["sources"] + manifest["mathlib_marker"])
    result = restore_files(DONOR_ROOT, root, manifest["artifacts"], artifact_paths(), checkpoint=budget.check)
    result.update({"manifest_sha256": hashlib.sha256(raw).hexdigest(),
                   "capture": manifest["capture"], "donor_run": DONOR_RUN,
                   "no_build_preflight_required": True})
    print(json.dumps({"rr01_cache_supplement": result}, sort_keys=True), flush=True)
    return result
