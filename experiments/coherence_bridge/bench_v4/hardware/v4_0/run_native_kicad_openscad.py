#!/usr/bin/env python3
"""
Coherence Lattice Bench v4.0.2 — Native KiCad 8 CLI (ERC + DRC) & Native OpenSCAD STL Verifier.

Runs the real vendor binaries installed on macOS:
  - /Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli sch erc --format json
  - /Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli pcb drc --format json
  - /Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD -D 'mode="..."' -o <stl> diamond_frame_v4.scad

Archives machine-readable native audit receipts under `hardware/v4_0/receipts/native_kicad_openscad_v4.json`
and exported 3D-printable STLs under `hardware/v4_0/cad/stl/`.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import time
from pathlib import Path
from typing import Dict, Any, List


BASE = Path(__file__).parent
RECEIPTS = BASE / "receipts"
STL_DIR = BASE / "cad" / "stl"

KICAD_CLI = Path.home() / "Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"
KICAD_CLI_SYS = Path("/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli")
OPENSCAD_BIN = Path("/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD")


def find_bin(preferred: Path, name: str, fallback: Path | None = None) -> str:
    if preferred.exists():
        return str(preferred)
    if fallback is not None and fallback.exists():
        return str(fallback)
    found = shutil.which(name)
    if found:
        return found
    raise FileNotFoundError(f"Native tool not found: {preferred} or {name} on PATH")


def summarize_kicad_report(report_path: Path) -> Dict[str, Any]:
    data = json.loads(report_path.read_text(encoding="utf-8"))
    by_type: Dict[str, int] = {}
    by_sev: Dict[str, int] = {"error": 0, "warning": 0, "exclusion": 0, "other": 0}
    sample_errors: List[Dict[str, Any]] = []

    def ingest_list(items: List[Dict[str, Any]]) -> None:
        for v in items:
            t = str(v.get("type", "unknown"))
            sev = str(v.get("severity", "other")).lower()
            by_type[t] = by_type.get(t, 0) + 1
            if sev in by_sev:
                by_sev[sev] += 1
            else:
                by_sev["other"] += 1
            if sev == "error" and len(sample_errors) < 12:
                sample_errors.append({"type": t, "description": v.get("description", "")})

    # ERC nests violations under sheets[].violations; DRC uses violations[] + unconnected_items[]
    if "sheets" in data:
        for sh in data["sheets"]:
            ingest_list(sh.get("violations", []))
    if "violations" in data:
        ingest_list(data["violations"])
    unconnected = data.get("unconnected_items", [])
    return {
        "kicad_version": data.get("kicad_version"),
        "severity_counts": by_sev,
        "violation_types": dict(sorted(by_type.items())),
        "unconnected_items_count": len(unconnected),
        "sample_errors": sample_errors,
    }


def run_native_kicad(kicad_cli: str) -> Dict[str, Any]:
    ver = subprocess.run([kicad_cli, "--version"], capture_output=True, text=True, check=True).stdout.strip()
    boards = ["rf_node_v4", "motherboard_v4", "analog_clr_bond_v4"]
    out: Dict[str, Any] = {"kicad_cli_version": ver, "boards": {}}
    native_dir = RECEIPTS / "native_kicad"
    native_dir.mkdir(parents=True, exist_ok=True)

    for b in boards:
        bdir = BASE / b
        sch = bdir / f"{b}.kicad_sch"
        pcb = bdir / f"{b}.kicad_pcb"
        erc_json = native_dir / f"{b}_erc.json"
        drc_json = native_dir / f"{b}_drc.json"

        # Note: kicad-cli returns exit code 5 when violations exist (even on clean run); parse JSON directly!
        erc_proc = subprocess.run(
            [kicad_cli, "sch", "erc", "--format", "json", "--severity-all", "-o", str(erc_json), str(sch)],
            capture_output=True, text=True, timeout=60,
        )
        drc_proc = subprocess.run(
            [kicad_cli, "pcb", "drc", "--format", "json", "--severity-all", "--refill-zones", "-o", str(drc_json), str(pcb)],
            capture_output=True, text=True, timeout=90,
        )
        b_res: Dict[str, Any] = {
            "erc_rc": erc_proc.returncode,
            "drc_rc": drc_proc.returncode,
        }
        if erc_json.exists():
            b_res["erc"] = summarize_kicad_report(erc_json)
        else:
            b_res["erc_stderr"] = erc_proc.stderr[-800:]
        if drc_json.exists():
            b_res["drc"] = summarize_kicad_report(drc_json)
        else:
            b_res["drc_stderr"] = drc_proc.stderr[-800:]
        out["boards"][b] = b_res
    return out


def run_native_openscad(openscad_bin: str) -> Dict[str, Any]:
    ver = subprocess.run([openscad_bin, "--version"], capture_output=True, text=True).stderr.strip() or \
          subprocess.run([openscad_bin, "--version"], capture_output=True, text=True).stdout.strip()
    scad = BASE / "cad" / "diamond_frame_v4.scad"
    STL_DIR.mkdir(parents=True, exist_ok=True)
    modes = ["phase0_bond", "phase1_star", "phase2_L2", "phase2_rod"]
    results: Dict[str, Any] = {"openscad_version": ver, "modes": {}}

    for m in modes:
        stl_out = STL_DIR / f"diamond_frame_v4_{m}.stl"
        proc = subprocess.run(
            [openscad_bin, "-D", f'mode="{m}"', "--export-format", "binstl", "-o", str(stl_out), str(scad)],
            capture_output=True, text=True, timeout=180,
        )
        info: Dict[str, Any] = {
            "rc": proc.returncode,
            "stl_path": str(stl_out),
            "bytes": stl_out.stat().st_size if stl_out.exists() else 0,
            "warnings": [ln for ln in (proc.stderr or "").splitlines() if "WARNING" in ln or "ERROR" in ln],
        }
        if stl_out.exists() and info["bytes"] > 84:
            raw = stl_out.read_bytes()
            tri_count = int.from_bytes(raw[80:84], "little")
            info["triangles"] = tri_count
        results["modes"][m] = info
    return results


def main() -> None:
    t0 = time.perf_counter()
    kicad_cli = find_bin(KICAD_CLI, "kicad-cli", KICAD_CLI_SYS)
    openscad_bin = find_bin(OPENSCAD_BIN, "openscad")
    report = {
        "schema": "bench-v4.0.2-native-kicad-openscad-audit",
        "kicad": run_native_kicad(kicad_cli),
        "openscad": run_native_openscad(openscad_bin),
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }
    out_path = RECEIPTS / "native_kicad_openscad_v4.json"
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
