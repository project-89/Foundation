"""One focused compilation, complete owned-declaration axiom audit, no retry."""
import hashlib
import json
from pathlib import Path
import re
import subprocess


def main():
    path = Path(__file__).with_name("Reliability.lean")
    source = path.read_text(encoding="utf-8")
    if re.search(r"\b(sorry|admit|native_decide|sorryAx)\b|^\s*(axiom|opaque|unsafe|partial)\b", source, re.M):
        raise ValueError("forbidden proof escape")
    names = re.findall(r"^(?:noncomputable )?(?:def|theorem) ([A-Za-z_][A-Za-z_0-9]*)", source, re.M)
    if not names or len(names) != len(set(names)):
        raise ValueError("invalid owned declaration inventory")
    audit = source + "\n" + "\n".join(f"#print axioms RR01.{name}" for name in names) + "\n"
    compiled = subprocess.run(["lake", "env", "lean", "--stdin"], input=audit,
                              text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    print(compiled.stdout, end="", flush=True)
    print(compiled.stderr, end="", flush=True)
    if compiled.returncode:
        raise RuntimeError(f"focused Lean command failed: {compiled.returncode}; no automatic retry")
    allow = {"propext", "Classical.choice", "Quot.sound"}
    results = {}
    for name in names:
        full = f"RR01.{name}"
        match = re.search(r"'" + re.escape(full) + r"' depends on axioms: \[([^\]]*)\]", compiled.stdout, re.S)
        if match:
            axioms = {a.strip() for a in match.group(1).split(",") if a.strip()}
        elif f"'{full}' does not depend on any axioms" in compiled.stdout:
            axioms = set()
        else:
            raise ValueError(f"missing owned axiom result: {full}")
        if not axioms <= allow:
            raise ValueError(f"disallowed axioms: {full}: {sorted(axioms - allow)}")
        results[full] = sorted(axioms)
    print(json.dumps({"source_sha256": hashlib.sha256(source.encode()).hexdigest(),
                      "owned_axioms": results, "registry_promotion": False}, sort_keys=True))


if __name__ == "__main__":
    main()
