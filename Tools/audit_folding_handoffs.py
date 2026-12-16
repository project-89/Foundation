"""Read-only derivation audit of the locked LP094–100 artifacts. Standard library only.

Print reproducible diagnostics without importing the simulators, changing any decision
or treating contacts chosen by the model as externally labeled ground truth.
"""
import ast
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LP = ROOT / "experiments" / "lattice_physics"
RESULTS = LP / "results"
PRIMARY = ("1le1", "1l2y", "1fsd", "1vii", "1crn", "1pgb")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def literals(path, names):
    """Read only the selected top-level numeric constants and literal tables."""
    result = {}
    for node in ast.parse(path.read_text()).body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in names:
                    result[target.id] = ast.literal_eval(node.value)
    require(result.keys() == set(names), f"Missing constants in {path.name}")
    return result


def nuclear_transfer(r94, r95, r96, atoms):
    driver94 = LP / "exp_lp094_skyrmion_platonic_nuclei.py"
    driver95 = LP / "exp_lp095_periodic_table_stiefel_settling.py"
    driver96 = LP / "exp_lp096_living_covalent_bonding_and_cgc.py"
    handoff = r94["parts"]["test5_adaptive_and_handoff"]["rung24_nuclear_meta_oscillator_handoff"]
    overlap = r95["parts"]["t5_rung23_overlap"]
    require(digest(driver94) == overlap["upstream_script_sha256"], "LP094 driver changed")
    require(digest(driver95) == atoms["provenance"]["lp095_script_sha256"], "LP095 driver changed")
    require(digest(driver96) == r96["provenance"]["driver_sha256"], "LP096 driver changed")
    const = literals(driver95, ["RUNG23_NUCLEI_EXPORTS", "FM_TO_BOHR", "HARTREE_TO_EV"])
    table = const["RUNG23_NUCLEI_EXPORTS"]
    fields = ("E_L_isolated", "E_F_isolated", "E_L_sensitivity_drift_plus_GK", "R_rms_L")
    for b in range(1, 5):
        for key in fields:
            require(table[b][key] == handoff["nuclei"][f"B{b}"][key], f"Mismatch B{b} {key}")
    he = table[4]
    length = he["R_rms_exp_fm"] / he["R_rms_L"] * const["FM_TO_BOHR"]
    energy = he["mass_exp_MeV"] * 1e6 / const["HARTREE_TO_EV"] / he["E_L_isolated"]
    scale = energy / length**3
    key = "U_STAR_RUNG23_HA_PER_BOHR3"
    for anchor in (overlap["u_star_Rung23_Ha_per_bohr3"], literals(driver96, [key])[key],
                   atoms["provenance"]["u_star_Ha_per_bohr3"]):
        require(math.isclose(scale, anchor, rel_tol=1e-14), "Vacuum scale discrepancy")
    return {"copied_lattice_values": 4 * len(fields), "helium_scale_Ha_per_bohr3": scale,
            "neutral_atomic_form_factors": len(atoms["elements"])}


def torsion(r96, r99):
    scan = r96["T2_reactions"]["R5_Amide_Peptide_Surrogate"]["formamide_level4_torsion_631Gdp"]["scan"]
    require([s["omega_deg"] for s in scan] == list(range(0, 91, 15)), "Incomplete scan")
    v = r99["provenance"]["params"]["v_amide"]
    rows = []
    for s in scan:
        # LP096 measures displacement from planarity. LP099 uses trans omega = pi.
        delta = math.radians(s["omega_deg"])
        fitted = 0.5 * v * (1 + math.cos(math.pi + delta))
        rows.append({"degrees": s["omega_deg"], "scan": s["dE_rot_kcal"],
                     "surrogate": fitted, "scan_minus_surrogate": s["dE_rot_kcal"] - fitted})
    p01 = r99["P0_selftests"]["P01"]
    require(math.isclose(rows[-1]["surrogate"], p01["formamide_V_90_kcal"], abs_tol=1e-12,
                         rel_tol=0), "Calibration endpoint discrepancy")
    drops = {k: 100 * (1 - scan[-1][k] / scan[0][k])
             for k in ("b_pi_pz_sv1_CN", "c_CN", "K_star_CN")}
    return {"LP096_endpoint_decrease_percent": drops, "formamide_kcal_per_mol": rows}


def contact_windows(r99):
    # Rounded, already selected by the model, from reference-started relaxation.
    # The alternate reference 2gb1 does not count as another primary target.
    out = {}
    r = r99["provenance"]["params"]["r_ext"]
    require(r == 6, "Different coordination from the canonical example")
    for name in PRIMARY:
        rows = r99["T1_native_and_funnel"][name]["native_living_contacts"]
        c = [row["c"] for row in rows]
        require(all(math.isfinite(a) and a - 0.00005 > 4/r for a in c),
                f"Supercritical classification ambiguous for {name}")
        require(all(abs(a - 5/6) > 0.00005 for a in c), f"Rounding ambiguity for {name}")
        out[name] = {"exported": len(c), "below_example_5_over_6": sum(a < 5/6 for a in c)}
    return out


def main():
    paths = {n: RESULTS / f"exp_lp{n:03}_results.json" for n in (94, 95, 96, 99, 100)}
    atoms = RESULTS / "exp_lp096_r3d_10elem_form_factors.json"
    for p in (paths[96], paths[99], paths[100], atoms):
        require(digest(p) == p.with_suffix(".json.sha256").read_text().split()[0],
                f"SHA-256 mismatch for {p.name}")
    r94, r95, r96, r99, r100 = (json.loads(paths[n].read_bytes()) for n in (94, 95, 96, 99, 100))
    require(digest(atoms) == r96["T0_r3d_form_factors"]["export_sha256"], "Wrong export")
    for rel, sha in r100["provenance"]["inputs"].items():
        require(digest(ROOT / rel) == sha, f"LP100 input mismatch for {rel}")
    report = {
        "sha256": {p.name: digest(p) for p in (*paths.values(), atoms)},
        "LP094_to_LP096": nuclear_transfer(r94, r95, r96, json.loads(atoms.read_bytes())),
        "LP096_to_LP099": torsion(r96, r99),
        "LP099_reference_started_selected_contacts": contact_windows(r99),
        "LP100_recorded_gates": r100["summary"]["gates"],
    }
    print(json.dumps(report, allow_nan=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
