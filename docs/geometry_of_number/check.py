"""Replay final notebook provenance from a read-only Git object store and check Foundation."""
import argparse
import ast
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = "75febf39fda682137d836db662630be3caa73ea7"
TRACK = "experiments/geometry_of_number"
PREFIX = "Foundation.GeometryOfNumber."
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def declarations(text):
    return re.findall(r"^theorem (\w+)", text, re.M)


def notebook(repo):
    def read(path):
        return subprocess.check_output(["git", "-C", repo, "show", f"{SOURCE}:{TRACK}/{path}"])

    # Read PROOF_DIRS as data. Do not run the notebook or scan for superseded receipts.
    tree = ast.parse(read("notebook/build.py"))
    folders = ast.literal_eval(next(node.value for node in tree.body if isinstance(node, ast.Assign)
                                    and node.targets[0].id == "PROOF_DIRS"))
    expected, bodies = {}, {}
    pins = {p["name"]: p["rev"] for p in json.loads((ROOT / "lake-manifest.json").read_text())["packages"]}
    for folder in folders:
        receipt = json.loads(read(f"{folder}/receipt.json"))
        require(receipt["toolchain"] == (ROOT / "lean-toolchain").read_text().strip(), folder)
        require(receipt["mathlib"] == pins["mathlib"], folder)
        for file, digest in receipt.get("definitions", {}).items():
            require(sha((ROOT / "Foundation" / file).read_bytes()) == digest, file)
        if "foundation" in receipt:
            subprocess.run(["git", "merge-base", "--is-ancestor", receipt["foundation"], "HEAD"],
                           cwd=ROOT, check=True)
        if folder == "choice":
            require(sha(read("clifford_cycle/receipt.json")) == receipt["parent_receipt_sha256"],
                    "choice parent receipt")
            require(sha(read("clifford_cycle/Triangle.lean")) == receipt["triangle_sha256"],
                    "choice parent source")
        for file, proof in receipt["proofs"].items():
            path = f"{folder}/{file}"
            original = read(path)
            require(sha(original) == proof["sha256"], path)
            bodies[path] = original.decode()
            for name, axioms in proof["dependencies"].items():
                require(name not in expected, f"duplicate in receipts: {name}")
                expected[name] = (path, set(axioms))
    require(len(expected) == 73, "wrong final receipt count")
    return expected, bodies


def check_map(expected, bodies):
    with (HERE / "theorems.tsv").open() as stream:
        rows = list(csv.reader(stream, delimiter="\t"))[1:]
    require(len(rows) == len(expected) and {row[1] for row in rows} == expected.keys(),
            "theorem map coverage")
    mapped = {}
    for source, old, target, new in rows:
        path, axioms = expected[old]
        require(source == path and new == "Foundation." + old, old)
        body = (ROOT / target).read_text()
        require(new.removeprefix(PREFIX) in declarations(body), target)
        mapped[new] = axioms

    # Compare all definitions, theorem statements and proof scripts, including
    # section variables. The only split is the pair of alignment-law theorems.
    def section(text):
        return text.replace("Foundation.GeometryOfNumber", "GeometryOfNumber").split(
            "namespace GeometryOfNumber\n", 1)[1].rsplit("end GeometryOfNumber", 1)[0].strip()

    for source, original in bodies.items():
        targets = {row[2] for row in rows if row[0] == source}
        body = section(original)
        if source == "clifford_cycle/Triangle.lean":
            higher, = (path for path in targets if path.endswith("/Rephasing.lean"))
            targets.remove(higher)
            header = "open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds"
            start = body.index("/-- Using the same coupling")
            middle = body.index("/-- Powers of two")
            last = body.index("/-- The whole landscape")
            end = body.rindex("\nend")
            drift = header + "\n\n" + body[start:middle] + body[last:end].rstrip()
            require(section((ROOT / higher).read_text()) == drift, higher)
            body = (body[:start] + body[middle:last] + "end").replace(header + "\n", "")
        target, = targets
        require(section((ROOT / target).read_text()) == body, target)
    return mapped


def audit(mapped):
    public = [PREFIX + name for file in (ROOT / "Foundation").glob("Rung*/GeometryOfNumber/*.lean")
              for name in declarations(file.read_text())]
    registry = (ROOT / "generated/registry.yaml").read_text()
    entries = [block for block in registry.split("  - decl: ") if block.startswith(PREFIX)]
    require(len(entries) == len(public) == len(set(public)), "registry count")
    registered = {}
    for block in entries:
        name, *fields = block.splitlines()
        record = dict(field.strip().split(": ", 1) for field in fields if field.strip())
        require(record["kind"] == "proven" and record["sorry"] == "false", name)
        registered[name] = set(re.findall(r"[\w.]+", record["axiom_basis"]))
    require(registered.keys() == set(public), "public theorem registry mismatch")
    commands = "import Foundation\n" + "".join(f"#print axioms {name}\n" for name in sorted(public))
    result = subprocess.run(["lake", "--no-cache", "env", "lean", "--stdin"],
                            cwd=ROOT, input=commands, text=True, stdout=subprocess.PIPE)
    print(result.stdout, end="")
    result.check_returncode()
    printed = {name: set(re.findall(r"[\w.]+", basis)) for name, basis in re.findall(
        r"'(Foundation\.GeometryOfNumber\.\w+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",
        result.stdout)}
    require(printed == registered, "printed basis differs from registry")
    for name, basis in printed.items():
        require(basis <= ALLOWED, name)
    for name, basis in mapped.items():
        require(printed[name] == basis, f"changed source basis: {name}")
    print(f"PASS {len(mapped)} mapped, {len(public) - len(mapped)} additional, {len(printed)} bases")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platonic_manifolds", type=Path, help="repository containing the pinned commit")
    audit(check_map(*notebook(parser.parse_args().platonic_manifolds)))
