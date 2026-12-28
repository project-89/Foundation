"""Check the compiled library and generated reports inside a verified Lake environment."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ("registry.yaml", "bridge_audit.json", "BRIDGE_AUDIT.md")


def check_imports(root, scratch):
    # Ask Lean for the transitive imports. An old .olean on disk is not evidence
    # that today's Foundation.lean includes the corresponding proof.
    probe = scratch / "Imports.lean"
    probe.write_text(
        'import Foundation\n'
        'open Lean in\n'
        'run_cmd do\n'
        '  for mod in (← getEnv).header.moduleNames do\n'
        '    if mod.getRoot == `Foundation then IO.println s!"module {mod}"\n',
        encoding="utf-8",
    )
    output = subprocess.check_output(["lean", str(probe)], cwd=root, text=True)
    imported = {line.removeprefix("module ") for line in output.splitlines()
                if line.startswith("module ")}
    sources = {".".join(p.relative_to(root).with_suffix("").parts)
               for p in (root / "Foundation").rglob("*.lean")}
    missing = sorted(sources - imported)
    if missing:
        raise SystemExit("Missing from Foundation.lean imports: " + ", ".join(missing))
    print(f"Verified {len(sources)} Foundation modules in the compiled import graph.", flush=True)


def check_reports(root, scratch, command):
    # gen_views reads its allowlist and writes its reports relative to cwd.
    # Compare actual bytes even when Git would ignore a working-tree difference.
    shutil.copyfile(root / "AXIOM_ALLOWLIST.txt", scratch / "AXIOM_ALLOWLIST.txt")
    (scratch / "generated").mkdir()
    subprocess.run(command, cwd=scratch, check=True)
    stale = [name for name in REPORTS
             if (scratch / "generated" / name).read_bytes() != (root / "generated" / name).read_bytes()]
    if stale:
        raise SystemExit("Stale math reports: " + ", ".join(stale)
                         + ". Regenerate with lake --no-cache exe gen_views.")


def main():
    # Keep the pinned toolchain in scope in both workspaces.
    with tempfile.TemporaryDirectory(dir=ROOT / ".lake", prefix="verify-") as tmp:
        scratch = Path(tmp)
        check_imports(ROOT, scratch)
        if sys.argv[1:] == ["--native"]:
            command = [str(ROOT / ".lake/build/bin/gen_views")]
        elif not sys.argv[1:]:
            command = ["lean", "--run", str(ROOT / "Tools/GenViews.lean")]
        else:
            raise SystemExit("expected --native or no arguments")
        check_reports(ROOT, scratch, command)
        print("Math registry and both bridge reports match.", flush=True)


if __name__ == "__main__":
    main()
