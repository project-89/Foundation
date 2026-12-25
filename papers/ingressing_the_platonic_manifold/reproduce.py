#!/usr/bin/env python3
"""Deterministic verification and theorem-citation extractor for LP-01:
Ingressing the Platonic Manifold (project-89/Foundation).

Pure Python standard library only. Runs identically under `python3 -I -B` and
`python3 -I -B -O` with zero external dependencies and zero side effects in
default verification mode.

Usage:
  python3 -I -B papers/ingressing_the_platonic_manifold/reproduce.py
  python3 -I -B papers/ingressing_the_platonic_manifold/reproduce.py --generate
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys
import zlib
from typing import Any

PAPER_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = PAPER_DIR.parent.parent

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
ALLOWED_TIERS = {
    "PROVEN (Lean 4)",
    "ALGEBRAIC IDENTITY",
    "MEASURED (Audited)",
    "PRELIMINARY / EXPLORATORY",
    "HYPOTHESIS",
    "FALSIFIED / RETIRED",
}

# Curated LP-01 theorem families mapped directly to Foundation source modules.
# Every declaration is resolved directly against generated/registry.yaml.
LP01_MODULES: list[dict[str, str]] = [
    {
        "group": "A. Unified Substrate, Free Coherence Capital & Thermal Separation (Rung 0)",
        "label": "MotherPrimitive.lean",
        "path": "Foundation/Rung0_Substrate/MotherPrimitive.lean",
        "role": "Matrix-oscillator interaction energy H_G(U) = -sum K_ij Re Tr(U_i^dagger R_ij U_j)",
    },
    {
        "group": "A. Unified Substrate, Free Coherence Capital & Thermal Separation (Rung 0)",
        "label": "CliffordMotherPrimitive.lean",
        "path": "Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean",
        "role": "Coordinate-free Clifford Mother Primitive, bivector splitting, and CliffordCLR activation",
    },
    {
        "group": "A. Unified Substrate, Free Coherence Capital & Thermal Separation (Rung 0)",
        "label": "Spine.lean",
        "path": "Foundation/Rung0_Substrate/Spine.lean",
        "role": "Canonical phase/bond spine embedding and CLR drift specialization",
    },
    {
        "group": "A. Unified Substrate, Free Coherence Capital & Thermal Separation (Rung 0)",
        "label": "CLR.lean",
        "path": "Foundation/Rung0_Substrate/CLR.lean",
        "role": "Bulk Coherence Learning Rule von Mises gradient structure",
    },
    {
        "group": "A. Unified Substrate, Free Coherence Capital & Thermal Separation (Rung 0)",
        "label": "JointCoherenceAscent.lean",
        "path": "Foundation/Rung0_Substrate/JointCoherenceAscent.lean",
        "role": "Joint phase-bond free coherence capital F = I_phi - sum U_r(k_e) ascent",
    },
    {
        "group": "A. Unified Substrate, Free Coherence Capital & Thermal Separation (Rung 0)",
        "label": "SpineCoherenceAscent.lean",
        "path": "Foundation/Rung0_Substrate/SpineCoherenceAscent.lean",
        "role": "Spine-rooted equivalence between freeCapital and canonical Kuramoto/CLR flow",
    },
    {
        "group": "A. Unified Substrate, Free Coherence Capital & Thermal Separation (Rung 0)",
        "label": "FiniteNonequilibriumFreeEnergy.lean",
        "path": "Foundation/Rung0_Substrate/FiniteNonequilibriumFreeEnergy.lean",
        "role": "Isothermal Helmholtz nonequilibrium free energy F[p] - F_eq = beta^-1 D_KL(p || p_eq)",
    },
    {
        "group": "A. Unified Substrate, Free Coherence Capital & Thermal Separation (Rung 0)",
        "label": "ThermalJointCoherenceAscent.lean",
        "path": "Foundation/Rung0_Substrate/ThermalJointCoherenceAscent.lean",
        "role": "Stochastic thermal coherence capital F_T = E_q[F] + T S_Sh[q] joint ascent",
    },
    {
        "group": "B. Metriplectic Unification, Spectral-Free Capital & Living-Lattice Cognition (Rung 0)",
        "label": "LivingLLGGyrotropicCoherence.lean",
        "path": "Foundation/Rung0_Substrate/LivingLLGGyrotropicCoherence.lean",
        "role": "Zero-cost gyrotropic precession, chirality reflection, and stale-bond escape",
    },
    {
        "group": "B. Metriplectic Unification, Spectral-Free Capital & Living-Lattice Cognition (Rung 0)",
        "label": "FiniteStepAlternatingCoherenceAscent.lean",
        "path": "Foundation/Rung0_Substrate/FiniteStepAlternatingCoherenceAscent.lean",
        "role": "Whole-network finite-step alternating ascent across smooth R_0 and bistable R_gww",
    },
    {
        "group": "B. Metriplectic Unification, Spectral-Free Capital & Living-Lattice Cognition (Rung 0)",
        "label": "MaxwellMetriplecticCore.lean",
        "path": "Foundation/Rung0_Substrate/MaxwellMetriplecticCore.lean",
        "role": "Exact bath-augmented GENERIC lift, episode-plane Lie-Poisson, Clifford bivector & Halmos dilation",
    },
    {
        "group": "B. Metriplectic Unification, Spectral-Free Capital & Living-Lattice Cognition (Rung 0)",
        "label": "MaxwellMetriplecticDissipation.lean",
        "path": "Foundation/Rung0_Substrate/MaxwellMetriplecticDissipation.lean",
        "role": "SU(2) CLR profile, opponent channels, physical-time depletion & archive cooling clock",
    },
    {
        "group": "B. Metriplectic Unification, Spectral-Free Capital & Living-Lattice Cognition (Rung 0)",
        "label": "MaxwellMetriplecticUnification.lean",
        "path": "Foundation/Rung0_Substrate/MaxwellMetriplecticUnification.lean",
        "role": "Non-reducibility of J to M, Onsager reciprocity, Clifford cancellation & ReafferentCut wall",
    },
    {
        "group": "B. Metriplectic Unification, Spectral-Free Capital & Living-Lattice Cognition (Rung 0)",
        "label": "SpectralFreeCoherenceCapital.lean",
        "path": "Foundation/Rung0_Substrate/SpectralFreeCoherenceCapital.lean",
        "role": "Unified F_spec-free = F + T_spec S_2(rho_gram), non-collapsing coexistence & divergence laws",
    },
    {
        "group": "B. Metriplectic Unification, Spectral-Free Capital & Living-Lattice Cognition (Rung 0)",
        "label": "LivingLatticeArbitrationAndReciprocalFeedback.lean",
        "path": "Foundation/Rung0_Substrate/LivingLatticeArbitrationAndReciprocalFeedback.lean",
        "role": "Evidence-gated prior-vs-live arbitration, reciprocal phase-bond lock & O(D) commutation",
    },
    {
        "group": "B. Metriplectic Unification, Spectral-Free Capital & Living-Lattice Cognition (Rung 0)",
        "label": "ContinuousThoughtAndOscillatorRoutingLaws.lean",
        "path": "Foundation/Rung0_Substrate/ContinuousThoughtAndOscillatorRoutingLaws.lean",
        "role": "Two-stage resonant routing, polar role binding, silent ReafferentCut deliberation & detuned lock",
    },
    {
        "group": "C. Cross-Scale Bridges: Memory, Hankel Realization & Perturbational Consciousness (Rung 0)",
        "label": "WorkingContextDelayedCredit.lean",
        "path": "Foundation/Rung0_Substrate/WorkingContextDelayedCredit.lean",
        "role": "Passive-carry erasure, write-gated working context & forward-adjoint eligibility equivalence",
    },
    {
        "group": "C. Cross-Scale Bridges: Memory, Hankel Realization & Perturbational Consciousness (Rung 0)",
        "label": "RawTokenHankelRealizationAndNewtonSnapping.lean",
        "path": "Foundation/Rung0_Substrate/RawTokenHankelRealizationAndNewtonSnapping.lean",
        "role": "Centered affine Hankel realization, GL(D) defect invariance & Newton operator snapping",
    },
    {
        "group": "C. Cross-Scale Bridges: Memory, Hankel Realization & Perturbational Consciousness (Rung 0)",
        "label": "HankelRealizationEntanglement.lean",
        "path": "Foundation/Rung0_Substrate/HankelRealizationEntanglement.lean",
        "role": "Past-future Hankel density operators, Renyi-2 entanglement & Born-QMPS positivity",
    },
    {
        "group": "C. Cross-Scale Bridges: Memory, Hankel Realization & Perturbational Consciousness (Rung 0)",
        "label": "GoCMeasurementInvarianceAndPoiseLaws.lean",
        "path": "Foundation/Rung0_Substrate/GoCMeasurementInvarianceAndPoiseLaws.lean",
        "role": "27 GoC laws: signed holonomy, CAR nematic cure, Egregium curvature & causal demarcation N1-L..N7-L",
    },
    {
        "group": "D. Molecular Manifold Geometry & Conformational Ensembles (Rung 2)",
        "label": "MolecularFieldGeometry.lean",
        "path": "Foundation/Rung2_Matter_3D/MolecularFieldGeometry.lean",
        "role": "50 theorems: 3D Gaussian field Bochner overlap, E(3) invariance, chiral obstruction & Schur fusion",
    },
    {
        "group": "D. Molecular Manifold Geometry & Conformational Ensembles (Rung 2)",
        "label": "DarbouxEnsembleGeometry.lean",
        "path": "Foundation/Rung2_Matter_3D/DarbouxEnsembleGeometry.lean",
        "role": "41 theorems: SO(3) Darboux local frames, Haussler R-convolution PSD & Boltzmann conformer ensembles",
    },
    {
        "group": "E. Emergent Gauge, Quantum-Correlation, Horizon & Peptide Bridges (Rungs 2–3, Candidate Framework)",
        "label": "Dirac.lean",
        "path": "Foundation/Rung2_Matter_3D/Dirac.lean",
        "role": "Bipartite chiral grading {Gamma, H} = 0 and Cl(3) anticommutator {sigma_x, sigma_y} = 0",
    },
    {
        "group": "E. Emergent Gauge, Quantum-Correlation, Horizon & Peptide Bridges (Rungs 2–3, Candidate Framework)",
        "label": "DiracVelocity.lean",
        "path": "Foundation/Rung2_Matter_3D/DiracVelocity.lean",
        "role": "Peierls velocity exclusion and tetrahedral v_D^2 >= 1/3 paramagnetic threshold",
    },
    {
        "group": "E. Emergent Gauge, Quantum-Correlation, Horizon & Peptide Bridges (Rungs 2–3, Candidate Framework)",
        "label": "LatticeYangMillsOSTensorBornAndKaehler.lean",
        "path": "Foundation/Rung2_Matter_3D/LatticeYangMillsOSTensorBornAndKaehler.lean",
        "role": "SU(2) Wilson action & Gauss law, OS reflection positivity / Q8 singlet, Busch-Gleason & Kaehler boundary",
    },
    {
        "group": "E. Emergent Gauge, Quantum-Correlation, Horizon & Peptide Bridges (Rungs 2–3, Candidate Framework)",
        "label": "BellChshTsirelsonAndSpinDoubleCover.lean",
        "path": "Foundation/Rung2_Matter_3D/BellChshTsirelsonAndSpinDoubleCover.lean",
        "role": "Bell-CHSH LHV ceiling |S| <= 2, singlet 2*sqrt(2), Tsirelson SOS & SU(2) -> SO(3) double cover",
    },
    {
        "group": "E. Emergent Gauge, Quantum-Correlation, Horizon & Peptide Bridges (Rungs 2–3, Candidate Framework)",
        "label": "BlackHoleEntropySakharovAreaLawAndHorizonCoherence.lean",
        "path": "Foundation/Rung2_Matter_3D/BlackHoleEntropySakharovAreaLawAndHorizonCoherence.lean",
        "role": "Peschel area law, replica conical Sakharov S_EE = S_BH cancellation & CLR horizon monotonicity",
    },
    {
        "group": "E. Emergent Gauge, Quantum-Correlation, Horizon & Peptide Bridges (Rungs 2–3, Candidate Framework)",
        "label": "MotherPrimitivePhysicsBridges.lean",
        "path": "Foundation/Rung2_Matter_3D/MotherPrimitivePhysicsBridges.lean",
        "role": "8 rooted Rung-2 physics bridges from MotherPrimitive & SpineSU2 across YM, OS, acoustics & gravity",
    },
    {
        "group": "E. Emergent Gauge, Quantum-Correlation, Horizon & Peptide Bridges (Rungs 2–3, Candidate Framework)",
        "label": "LivingPeptideCliffordRotorsAndKineticAnnealing.lean",
        "path": "Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean",
        "role": "5 Rung-3 protein-folding theorems: SE(3) peptide rotors, kinetic annealing & RMSD/TM-score laws",
    },
]


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_registry_yaml(path: pathlib.Path) -> tuple[int, list[dict[str, Any]]]:
    text = path.read_text(encoding="utf-8")
    declared_count = None
    nodes: list[dict[str, Any]] = []
    cur: dict[str, Any] | None = None
    for line in text.splitlines():
        if line.startswith("node_count:"):
            declared_count = int(line.split(":", 1)[1].strip())
        elif line.startswith("  - decl: "):
            if cur is not None:
                nodes.append(cur)
            cur = {"decl": line.split("  - decl: ", 1)[1].strip()}
        elif cur is not None:
            m = re.match(r"^    ([a-z_]+):\s*(.*)$", line)
            if m:
                k, v = m.group(1), m.group(2).strip()
                if k == "rung":
                    cur[k] = int(v)
                elif k == "sorry":
                    cur[k] = v == "true"
                elif k == "axiom_basis":
                    inner = v.strip("[]").strip()
                    cur[k] = [x.strip() for x in inner.split(",") if x.strip()]
                elif k == "title":
                    if len(v) >= 2 and v[0] == '"' and v[-1] == '"':
                        v = v[1:-1].replace('\\"', '"')
                    cur[k] = v
                else:
                    cur[k] = v
    if cur is not None:
        nodes.append(cur)
    if declared_count is None:
        raise ValueError("Missing node_count header in generated/registry.yaml")
    if declared_count != len(nodes):
        raise ValueError(f"registry.yaml node_count={declared_count} != parsed {len(nodes)}")
    return declared_count, nodes


def extract_module_nodemeta_decls(lean_path: pathlib.Path, decl_set: set[str]) -> list[str]:
    text = lean_path.read_text(encoding="utf-8")
    # Collect explicit namespaces to resolve short `decl := ``foo` identifiers cleanly.
    namespaces: list[str] = []
    ns_stack: list[str] = []
    decls_resolved: list[str] = []
    decl_re = re.compile(r"decl\s*:=\s*``([A-Za-z0-9_'.]+)")
    ns_re = re.compile(r"^namespace\s+([A-Za-z0-9_.]+)")
    end_re = re.compile(r"^end\s+([A-Za-z0-9_.]+)")

    for line in text.splitlines():
        m_ns = ns_re.match(line.strip())
        if m_ns:
            ns_stack.append(m_ns.group(1))
            namespaces.append(".".join(ns_stack))
            continue
        m_end = end_re.match(line.strip())
        if m_end and ns_stack and ns_stack[-1] == m_end.group(1):
            ns_stack.pop()
            continue
        for raw in decl_re.findall(line):
            candidates = []
            if raw in decl_set:
                candidates.append(raw)
            if ns_stack:
                full = ".".join(ns_stack) + "." + raw
                if full in decl_set:
                    candidates.append(full)
            for ns in reversed(namespaces):
                full = ns + "." + raw
                if full in decl_set:
                    candidates.append(full)
            if not candidates:
                suffix = "." + raw
                matches = sorted(d for d in decl_set if d.endswith(suffix))
                if len(matches) == 1:
                    candidates.append(matches[0])
            if not candidates:
                raise ValueError(
                    f"Could not resolve NodeMeta decl `{raw}` in {lean_path.relative_to(REPO_ROOT)}"
                )
            chosen = candidates[0]
            if chosen not in decls_resolved:
                decls_resolved.append(chosen)
    return decls_resolved


def build_inventory() -> tuple[dict[str, Any], str]:
    reg_path = REPO_ROOT / "generated/registry.yaml"
    ba_path = REPO_ROOT / "generated/bridge_audit.json"
    if not reg_path.is_file() or not ba_path.is_file():
        raise FileNotFoundError("Missing generated/registry.yaml or generated/bridge_audit.json")

    node_count, nodes = parse_registry_yaml(reg_path)
    ba = json.loads(ba_path.read_text(encoding="utf-8"))
    if ba.get("node_count") != node_count:
        raise ValueError(f"bridge_audit node_count={ba.get('node_count')} != registry {node_count}")

    by_decl = {n["decl"]: n for n in nodes}
    decl_set = set(by_decl)

    proven_nodes = [n for n in nodes if n.get("kind") == "proven"]
    assumed_nodes = [n for n in nodes if n.get("kind") != "proven"]
    sorry_nodes = [n["decl"] for n in nodes if n.get("sorry")]
    all_axioms = sorted({a for n in nodes for a in n.get("axiom_basis", [])})
    extra_axioms = sorted(set(all_axioms) - ALLOWED_AXIOMS)

    if sorry_nodes:
        raise ValueError(f"Unexpected sorry nodes in registry: {sorry_nodes}")
    if extra_axioms:
        raise ValueError(f"Disallowed axioms in registry: {extra_axioms}")

    rung_counts: dict[str, int] = {}
    for n in nodes:
        r = str(n["rung"])
        rung_counts[r] = rung_counts.get(r, 0) + 1

    # Extract per-module verified theorem records
    modules_out: list[dict[str, Any]] = []
    curated_decls_all: list[str] = []
    for entry in LP01_MODULES:
        mpath = REPO_ROOT / entry["path"]
        if not mpath.is_file():
            raise FileNotFoundError(f"Missing Lean module: {entry['path']}")
        decls = extract_module_nodemeta_decls(mpath, decl_set)
        if not decls:
            raise ValueError(f"Zero registered NodeMeta declarations found in {entry['path']}")
        records = []
        for d in decls:
            node = by_decl[d]
            if node.get("kind") != "proven" or node.get("sorry"):
                raise ValueError(f"Curated LP-01 declaration is not proven/sorry-free: {d}")
            bad_ax = set(node.get("axiom_basis", [])) - ALLOWED_AXIOMS
            if bad_ax:
                raise ValueError(f"Curated LP-01 declaration uses disallowed axioms {bad_ax}: {d}")
            records.append(
                {
                    "decl": d,
                    "rung": node["rung"],
                    "kind": node["kind"],
                    "root": node.get("root", ""),
                    "axiom_basis": node.get("axiom_basis", []),
                    "sorry": node.get("sorry", False),
                    "title": node.get("title", ""),
                }
            )
            curated_decls_all.append(d)
        modules_out.append(
            {
                "group": entry["group"],
                "label": entry["label"],
                "path": entry["path"],
                "sha256": sha256_file(mpath),
                "role": entry["role"],
                "registered_node_count": len(records),
                "declarations": records,
            }
        )

    inventory: dict[str, Any] = {
        "schema_version": 1,
        "paper_id": "LP-01",
        "title": "Ingressing the Platonic Manifold — Verified Foundation Lean 4 Theorem Inventory",
        "source_artifacts": {
            "generated/registry.yaml": sha256_file(reg_path),
            "generated/bridge_audit.json": sha256_file(ba_path),
        },
        "global_summary": {
            "node_count": node_count,
            "proven_count": len(proven_nodes),
            "assumed_count": len(assumed_nodes),
            "assumed_declarations": [
                {"decl": n["decl"], "rung": n["rung"], "title": n.get("title", "")}
                for n in assumed_nodes
            ],
            "sorry_count": len(sorry_nodes),
            "all_axioms": all_axioms,
            "rung_counts": rung_counts,
            "totals_by_semantic_tier": ba["totals_by_semantic_tier"],
            "summary_by_rung": ba["summary_by_rung"],
            "curated_module_count": len(modules_out),
            "curated_registered_node_count": len(curated_decls_all),
        },
        "modules": modules_out,
    }

    # Build deterministic Markdown appendix directly from the inventory
    lines: list[str] = [
        "# LP-01 Verified Theorem-Citation Appendix",
        "",
        "*Auto-generated deterministically by `papers/ingressing_the_platonic_manifold/reproduce.py` directly from `generated/registry.yaml` and `generated/bridge_audit.json` (zero manual transcription).*",
        "",
        "## 1. Global Foundation Kernel Certification Summary (`PROVEN (Lean 4)`)",
        "",
        f"- **Total Registered Lean 4 Nodes:** `{node_count}` (`{len(proven_nodes)}` `proven` + `{len(assumed_nodes)}` legacy `assumed`: `Foundation.Rung1.K_BKT`, bypassed by active 4D/5D `CliffordMotherPrimitive` physics)",
        f"- **Zero `sorry` / Zero Custom Axioms:** `sorry_count = {len(sorry_nodes)}`; axiom basis across all `{node_count}` nodes strictly $\\subseteq$ `{', '.join(all_axioms)}`.",
        f"- **Rung Distribution:** Rung 0 = `{rung_counts.get('0', 0)}`, Rung 1 = `{rung_counts.get('1', 0)}`, Rung 2 = `{rung_counts.get('2', 0)}`, Rung 3 = `{rung_counts.get('3', 0)}`.",
        f"- **Semantic Bridge Audit (`generated/bridge_audit.json`):** `spine_law_strict = {ba['totals_by_semantic_tier']['spine_law_strict']}`, `standalone_mathematics = {ba['totals_by_semantic_tier']['standalone_mathematics']}`, `spine_conjunction_bundle = {ba['totals_by_semantic_tier']['spine_conjunction_bundle']}`, `unrooted = {ba['totals_by_semantic_tier']['unrooted']}`, `controller = {ba['totals_by_semantic_tier']['controller']}`, `primitive_mention_only = {ba['totals_by_semantic_tier']['primitive_mention_only']}`, `eft_interface_bridged = {ba['totals_by_semantic_tier']['eft_interface_bridged']}`, `scaffold = {ba['totals_by_semantic_tier']['scaffold']}`.",
        f"- **Curated LP-01 Core Modules Verified:** `{len(modules_out)}` modules covering `{len(curated_decls_all)}` kernel-certified registered `NodeMeta` theorems (every declaration verified `kind = proven`, `sorry = false`, standard axioms only).",
        f"- **`generated/registry.yaml` SHA-256:** `{inventory['source_artifacts']['generated/registry.yaml']}`",
        f"- **`generated/bridge_audit.json` SHA-256:** `{inventory['source_artifacts']['generated/bridge_audit.json']}`",
        "",
        "## 2. Module-Level Summary Table",
        "",
        "| Module | Rung(s) | Registered `NodeMeta` Count | SHA-256 (16-hex) | Role in `LP-01` |",
        "|---|---|---:|---|---|",
    ]
    for mod in modules_out:
        rungs = sorted({str(d["rung"]) for d in mod["declarations"]})
        lines.append(
            f"| `{mod['path']}` | `R{','.join(rungs)}` | `{mod['registered_node_count']}` | `{mod['sha256'][:16]}` | {mod['role']} |"
        )

    lines.append("")
    lines.append("## 3. Complete Verified Declaration Ledger by Family")
    lines.append("")

    current_group = None
    for mod in modules_out:
        if mod["group"] != current_group:
            current_group = mod["group"]
            lines.append(f"### {current_group}")
            lines.append("")
        lines.append(
            f"#### `{mod['path']}` (`{mod['registered_node_count']}` registered nodes · SHA-256 `{mod['sha256']}`)"
        )
        lines.append("")
        lines.append("| Registered Lean 4 Declaration | Rung | Root | Axioms | Summary |")
        lines.append("|---|---:|---|---|---|")
        for d in mod["declarations"]:
            ax = ", ".join(d["axiom_basis"]) if d["axiom_basis"] else "(none)"
            title_clean = d["title"].replace("|", "\\|")
            lines.append(
                f"| `{d['decl']}` | `{d['rung']}` | `{d['root']}` | `{ax}` | {title_clean} |"
            )
        lines.append("")

    appendix_md = "\n".join(lines).rstrip() + "\n"
    return inventory, appendix_md


def check_no_workstation_leaks() -> list[str]:
    leaks: list[str] = []
    # Match generic absolute user-home prefixes without hardcoding any username.
    leak_pat = re.compile(r"(?:/(?:Users|home)/[^/\s\"']+|[A-Za-z]:\\+Users\\+[^\\\s\"']+)", re.IGNORECASE)
    leak_bytes_pat = re.compile(rb"(?:/(?:Users|home)/[^/\s\"'()<>]+|[A-Za-z]:\\+Users\\+[^\\\s\"'()<>]+)", re.IGNORECASE)
    stream_pat = re.compile(rb"stream(?:\r\n|\n)(.*?)endstream", re.DOTALL)
    for p in sorted(PAPER_DIR.rglob("*")):
        if not p.is_file():
            continue
        suf = p.suffix.lower()
        if suf in {".png", ".jpg", ".jpeg", ".webp", ".npz", ".gz"}:
            continue
        if suf == ".pdf":
            raw = p.read_bytes()
            if leak_bytes_pat.search(raw):
                leaks.append(f"{p.relative_to(REPO_ROOT)}:raw-pdf")
            for idx, m in enumerate(stream_pat.finditer(raw), 1):
                chunk = m.group(1)
                dec = None
                for candidate in (chunk, chunk[:-1] if chunk.endswith(b"\n") else chunk, chunk[:-2] if chunk.endswith(b"\r\n") else chunk):
                    try:
                        dec = zlib.decompress(candidate)
                        break
                    except zlib.error:
                        continue
                if dec is not None and leak_bytes_pat.search(dec):
                    leaks.append(f"{p.relative_to(REPO_ROOT)}:pdf-stream-{idx}")
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        for idx, ln in enumerate(text.splitlines(), 1):
            if p.name in {"reproduce.py", "build_pdfs.py"} and ("leak_pat" in ln or "leak_bytes_pat" in ln):
                continue
            if leak_pat.search(ln):
                leaks.append(f"{p.relative_to(REPO_ROOT)}:{idx}")
    return leaks


def verify_paper_json(proven_decls: set[str]) -> list[str]:
    pj_path = PAPER_DIR / "paper.json"
    if not pj_path.is_file():
        return ["[INFO] paper.json not present yet (skipping manifest check)"]
    m = json.loads(pj_path.read_text(encoding="utf-8"))
    msgs: list[str] = []
    if m.get("schema_version") != 1:
        raise ValueError("paper.json schema_version must be 1")
    if m.get("repo") != "project-89/Foundation":
        raise ValueError(f"Unexpected repo: {m.get('repo')}")
    if m.get("subpath") != "papers/ingressing_the_platonic_manifold":
        raise ValueError(f"Unexpected subpath: {m.get('subpath')}")
    title = m.get("title", "")
    if re.search(r"[\\{}$<>]|-?\d+(?:\.\d+)?em\b", title):
        raise ValueError(f"Raw LaTeX or forbidden macro in title: {title}")
    abstract = m.get("abstract", "")
    if not abstract or len(abstract) > 1920:
        raise ValueError(f"Invalid abstract length: {len(abstract)} (must be 1..1920)")
    for tier in m.get("evidence_tiers", []):
        if tier not in ALLOWED_TIERS:
            raise ValueError(f"Unsupported evidence tier: {tier}")
    lean_thms = m.get("lean_theorems", [])
    if not lean_thms:
        raise ValueError("paper.json lean_theorems must be non-empty")
    for decl in lean_thms:
        if decl not in proven_decls:
            raise ValueError(f"Unknown or unproven Lean declaration in paper.json: {decl}")
    reprod = REPO_ROOT / m["reproducer"]
    if not reprod.is_file():
        raise ValueError(f"Missing reproducer: {m['reproducer']}")
    for r in m.get("receipts", []):
        rpath = REPO_ROOT / r["path"]
        if not rpath.is_file():
            raise ValueError(f"Missing receipt file: {r['path']}")
        actual = sha256_file(rpath)
        if actual != r["sha256"]:
            raise ValueError(
                f"Receipt SHA-256 mismatch for {r['path']}: expected {r['sha256']}, got {actual}"
            )
    for a in m.get("audits", []):
        apath = PAPER_DIR / a["path"]
        if not apath.is_file():
            raise ValueError(f"Missing audit file: {a['path']}")
    manuscript = m.get("manuscript", "MANUSCRIPT.md")
    if not (PAPER_DIR / manuscript).is_file():
        raise ValueError(f"Missing manuscript file: {manuscript}")
    if m.get("pdf"):
        if not (PAPER_DIR / m["pdf"]).is_file():
            raise ValueError(f"Missing PDF file: {m['pdf']}")
    msgs.append(
        f"[OK] paper.json v1 verified (status={m.get('status')}, "
        f"{len(lean_thms)} proven lean_theorems, {len(m.get('receipts', []))} SHA-256 receipts, "
        f"{len(m.get('audits', []))} audit records, abstract={len(abstract)} chars <= 1920)"
    )
    return msgs


def main() -> int:
    parser = argparse.ArgumentParser(description="LP-01 deterministic verification and appendix builder")
    parser.add_argument(
        "--generate",
        action="store_true",
        help="Write receipts/foundation_theorem_inventory.json and THEOREM_CITATION_APPENDIX.md",
    )
    args = parser.parse_args()

    inventory, appendix_md = build_inventory()
    inv_json = json.dumps(inventory, indent=2, sort_keys=False) + "\n"

    inv_path = PAPER_DIR / "receipts/foundation_theorem_inventory.json"
    app_path = PAPER_DIR / "THEOREM_CITATION_APPENDIX.md"

    if args.generate:
        inv_path.parent.mkdir(parents=True, exist_ok=True)
        inv_path.write_text(inv_json, encoding="utf-8")
        app_path.write_text(appendix_md, encoding="utf-8")
        print(f"[GENERATED] {inv_path.relative_to(REPO_ROOT)} (SHA-256: {sha256_file(inv_path)})")
        print(f"[GENERATED] {app_path.relative_to(REPO_ROOT)} (SHA-256: {sha256_file(app_path)})")
    else:
        if not inv_path.is_file():
            raise FileNotFoundError(f"Missing generated inventory: {inv_path.relative_to(REPO_ROOT)}")
        if not app_path.is_file():
            raise FileNotFoundError(f"Missing generated appendix: {app_path.relative_to(REPO_ROOT)}")
        if inv_path.read_text(encoding="utf-8") != inv_json:
            raise ValueError("receipts/foundation_theorem_inventory.json is out of sync with registry.yaml")
        if app_path.read_text(encoding="utf-8") != appendix_md:
            raise ValueError("THEOREM_CITATION_APPENDIX.md is out of sync with registry.yaml")
        print(f"[OK] receipts/foundation_theorem_inventory.json exact match (SHA-256: {sha256_file(inv_path)})")
        print(f"[OK] THEOREM_CITATION_APPENDIX.md exact match (SHA-256: {sha256_file(app_path)})")

    gs = inventory["global_summary"]
    print(
        f"[OK] Foundation registry verified: {gs['node_count']} nodes "
        f"({gs['proven_count']} proven, {gs['assumed_count']} assumed, {gs['sorry_count']} sorry, "
        f"axioms={gs['all_axioms']})"
    )
    print(
        f"[OK] Curated LP-01 backbone: {gs['curated_module_count']} modules, "
        f"{gs['curated_registered_node_count']} proven NodeMeta declarations verified"
    )

    _, all_nodes = parse_registry_yaml(REPO_ROOT / "generated/registry.yaml")
    proven_decls = {n["decl"] for n in all_nodes if n.get("kind") == "proven" and not n.get("sorry")}
    for msg in verify_paper_json(proven_decls):
        print(msg)

    leaks = check_no_workstation_leaks()
    if leaks:
        raise ValueError(f"Workstation path leaks detected: {leaks}")
    print("[OK] Zero workstation path leaks across papers/ingressing_the_platonic_manifold/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
