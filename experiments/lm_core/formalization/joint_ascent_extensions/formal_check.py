#!/usr/bin/env python3
"""Formal check for the joint coherence ascent EXTENSIONS (LMHYP-0045). One focused build of four modules, a standalone
axiom audit of every theorem, and seven hostile mutations that must FAIL. Each mutation is a
mathematically FALSE variant of a load-bearing statement, not a proof-script perturbation. No science runs; no retry.

Modules (Foundation/Rung0_Substrate/):
  ThermalJointCoherenceAscent     noisy phases (detailed-balance master equation at the current couplings) + bulk A_K on
                                  the ensemble alignment: thermal free capital <A>+T*S-sum U non-decreasing
  JointCoherenceAscentExtensions  positivity invariance; matched structural term; conditional Fiedler instance
  JointCoherenceConvergence       capital bounded and convergent; dissipation integrable; liminf D = 0; Barbalat
  JointCoherenceConvergenceUC     D -> 0 unconditionally (coupling upper bound; uniform continuity)
Steps: SOURCE AUDIT (no escapes; exact ordered declaration lists), BUILD (`lake --no-cache build` of the four modules),
AXIOMS (`#print axioms`, each basis within propext / Classical.choice / Quot.sound), HOSTILE MUTATIONS:
  T1 thermal dissipation with -T*sigma          T2 bridge with +T*D (capital above equilibrium)
  E1 positivity without decay (k0 <= k t)       E2 structural dissipation with the wrong sign
  C1 capital bound without the r/4 term (false for large r)
  U1 coupling bound min instead of max          U2 k/R0(k) -> 1 at 0 instead of 2
Writes one JSON result to the --out path.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BASE = ROOT / "Foundation" / "Rung0_Substrate"
BLESSED = {"propext", "Classical.choice", "Quot.sound"}
MODULES = {
    "ThermalJointCoherenceAscent": {
        "ns": "Foundation.Rung0.ThermalJointCoherenceAscent.",
        "owned": ('alignment', 'gibbs', 'partition', 'meanAlign', 'thermalCapital', 'phase_capital_velocity', 'thermal_joint_dissipation', 'thermal_joint_coherence_ascent', 'thermal_joint_ascent_hebbian', 'thermalCapital_eq_equilibrium_sub_negentropy', 'thermalCapital_le_equilibrium', 'boltzmannRates_realize', 'node_thermal_joint_dissipation', 'node_thermal_joint_coherence_ascent', 'node_thermal_joint_ascent_hebbian', 'node_thermalCapital_equilibrium_bridge'),
        "theorems": ('phase_capital_velocity', 'thermal_joint_dissipation', 'thermal_joint_coherence_ascent', 'thermal_joint_ascent_hebbian', 'thermalCapital_eq_equilibrium_sub_negentropy', 'thermalCapital_le_equilibrium', 'boltzmannRates_realize'),
    },
    "JointCoherenceAscentExtensions": {
        "ns": "Foundation.Rung0.JointCoherenceAscent.",
        "owned": ('R0_pos_lt_self', 'clrDrift_ge_neg_mul', 'pos_of_linear_barrier', 'lower_bound_of_linear_barrier', 'clr_supersolution_pos', 'clr_coupling_pos', 'joint_coherence_ascent_on_interval', 'joint_energy_rate', 'clm_apply_eq_sum_partials', 'joint_dissipation_structural', 'joint_descent_structural', 'structuralDrift', 'structuralDrift_eq_mobility_form', 'structuralCapital', 'structural_coherence_ascent', 'structural_coupling_pos', 'structural_coherence_ascent_on_interval', 'bondWeights', 'bondWeights_symm', 'bondWeights_nonneg', 'bondWeights_edge_perturb', 'fiedler_partial_eq_gap', 'fiedler_coherence_ascent', 'node_clr_coupling_pos', 'node_joint_coherence_ascent_on_interval', 'node_joint_dissipation_structural', 'node_structural_coherence_ascent', 'node_fiedler_coherence_ascent'),
        "theorems": ('R0_pos_lt_self', 'clrDrift_ge_neg_mul', 'pos_of_linear_barrier', 'lower_bound_of_linear_barrier', 'clr_supersolution_pos', 'clr_coupling_pos', 'joint_coherence_ascent_on_interval', 'joint_energy_rate', 'clm_apply_eq_sum_partials', 'joint_dissipation_structural', 'joint_descent_structural', 'structuralDrift_eq_mobility_form', 'structural_coherence_ascent', 'structural_coupling_pos', 'structural_coherence_ascent_on_interval', 'bondWeights_symm', 'bondWeights_nonneg', 'bondWeights_edge_perturb', 'fiedler_partial_eq_gap', 'fiedler_coherence_ascent'),
    },
    "JointCoherenceConvergence": {
        "ns": "Foundation.Rung0.JointCoherenceConvergence.",
        "owned": ('R0_pos_of_pos', 'clrCostSlope_ge', 'clrCostSlope_le_on_unit', 'clrCost_one', 'clrCost_ge_of_one_le', 'clrCost_ge_of_le_one', 'capBound', 'bond_capital_le', 'freeCapital_le', 'dissipation', 'dissipation_nonneg', 'capital_hasDerivAt', 'joint_capital_monotoneOn', 'tendsto_of_monotoneOn_Ici', 'joint_capital_tendsto', 'dissipation_intervalIntegrable', 'joint_dissipation_integral_eq', 'joint_dissipation_integral_le', 'joint_dissipation_frequently_small', 'barbalat', 'joint_dissipation_tendsto_zero', 'coupling_pos_of_initial', 'joint_coherence_convergence', 'node_freeCapital_le', 'node_joint_capital_tendsto', 'node_joint_dissipation_integral_le', 'node_joint_dissipation_frequently_small', 'node_joint_coherence_convergence', 'node_barbalat', 'node_joint_dissipation_tendsto_zero'),
        "theorems": ('R0_pos_of_pos', 'clrCostSlope_ge', 'clrCostSlope_le_on_unit', 'clrCost_one', 'clrCost_ge_of_one_le', 'clrCost_ge_of_le_one', 'bond_capital_le', 'freeCapital_le', 'dissipation_nonneg', 'capital_hasDerivAt', 'joint_capital_monotoneOn', 'tendsto_of_monotoneOn_Ici', 'joint_capital_tendsto', 'dissipation_intervalIntegrable', 'joint_dissipation_integral_eq', 'joint_dissipation_integral_le', 'joint_dissipation_frequently_small', 'barbalat', 'joint_dissipation_tendsto_zero', 'coupling_pos_of_initial', 'joint_coherence_convergence'),
    },
    "JointCoherenceConvergenceUC": {
        "ns": "Foundation.Rung0.JointCoherenceConvergenceUC.",
        "owned": ('clrDrift_nonpos_of_ge', 'coupling_le_of_initial', 'abs_indicator_diff_le', 'abs_phaseGrad_le', 'abs_sub_le_of_deriv_bound', 'abs_clrDrift_le', 'ratioExt', 'tendsto_ratio_zero', 'ratioExt_continuousOn', 'bondTerm', 'bondTerm_eq', 'bondTerm_continuousOn', 'state', 'dissF', 'box', 'isCompact_box', 'dissipation_eq_dissF', 'dissF_continuousOn', 'dissipation_uniformContinuousOn', 'joint_dissipation_tendsto_zero_unconditional', 'node_coupling_le_of_initial', 'node_joint_dissipation_tendsto_zero_unconditional'),
        "theorems": ('clrDrift_nonpos_of_ge', 'coupling_le_of_initial', 'abs_indicator_diff_le', 'abs_phaseGrad_le', 'abs_sub_le_of_deriv_bound', 'abs_clrDrift_le', 'tendsto_ratio_zero', 'ratioExt_continuousOn', 'bondTerm_eq', 'bondTerm_continuousOn', 'isCompact_box', 'dissipation_eq_dissF', 'dissF_continuousOn', 'dissipation_uniformContinuousOn', 'joint_dissipation_tendsto_zero_unconditional'),
    },
}
MUTATIONS = {
    "T1_thermal_negative_sigma": ("ThermalJointCoherenceAscent",
        "      (T * rates.entropyProduction p +\n        ∑ e, mob (k t e) * (u (k t e) - meanAlign c p.probability e) ^ 2) t := by",
        "      (-(T * rates.entropyProduction p) +\n        ∑ e, mob (k t e) * (u (k t e) - meanAlign c p.probability e) ^ 2) t := by"),
    "T2_bridge_plus_negentropy": ("ThermalJointCoherenceAscent",
        "T * Real.log (partition T c k) - ∑ e, U (k e) - T * p.relativeEntropy (gibbs T c k) := by",
        "T * Real.log (partition T c k) - ∑ e, U (k e) + T * p.relativeEntropy (gibbs T c k) := by"),
    "E1_positivity_without_decay": ("JointCoherenceAscentExtensions",
        "HasDerivAt k (clrDrift η r (c s) (k s)) s)\n    (h0 : 0 < k 0) :\n    ∀ t ∈ Set.Icc 0 T, 0 < k t ∧ k 0 * Real.exp (-(η * (1 + 2 / r)) * t) ≤ k t :=",
        "HasDerivAt k (clrDrift η r (c s) (k s)) s)\n    (h0 : 0 < k 0) :\n    ∀ t ∈ Set.Icc 0 T, 0 < k t ∧ k 0 ≤ k t :="),
    "E2_structural_wrong_sign": ("JointCoherenceAscentExtensions",
        "      (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -\n        ∑ e, mob (k t e) * (u (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1)) ^ 2) t := by",
        "      (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) +\n        ∑ e, mob (k t e) * (u (k t e) - Real.cos (bondDiff g (φ t) e) - β * L (Pi.single e 1)) ^ 2) t := by"),
    "C1_capital_bound_without_quarter_r": ("JointCoherenceConvergence",
        "def capBound (r : ℝ) : ℝ := r / 4 + 1 / r + 1 + 2 / (r * Bessel.R0 1)",
        "def capBound (r : ℝ) : ℝ := 1 / r + 1 + 2 / (r * Bessel.R0 1)"),
    "U1_coupling_bound_min": ("JointCoherenceConvergenceUC",
        "    (e : Fin m) : ∀ t, 0 ≤ t → k t e ≤ max (k 0 e) (r / 2) := by",
        "    (e : Fin m) : ∀ t, 0 ≤ t → k t e ≤ min (k 0 e) (r / 2) := by"),
    "U2_ratio_limit_one": ("JointCoherenceConvergenceUC",
        "theorem tendsto_ratio_zero : Tendsto (fun k => k / Bessel.R0 k) (𝓝[>] 0) (𝓝 2) := by",
        "theorem tendsto_ratio_zero : Tendsto (fun k => k / Bessel.R0 k) (𝓝[>] 0) (𝓝 1) := by"),
}
ESCAPES = re.compile(r"\b(sorry|admit|native_decide|sorryAx|implemented_by|extern)\b|^\s*(axiom|opaque|unsafe|partial)\b", re.M)
DECL = re.compile(r"^(?:noncomputable )?(?:def|theorem|structure) ([A-Za-z_][A-Za-z_0-9.']*)", re.M)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def run(cmd, timeout):
    t0 = time.time()
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=timeout)
    return p.returncode, (p.stdout + p.stderr), round(time.time() - t0, 1)


def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1])
    out.parent.mkdir(parents=True, exist_ok=True)
    res = {"modules": {}}
    texts = {}
    for name, spec in MODULES.items():
        raw = (BASE / f"{name}.lean").read_bytes()
        text = raw.decode()
        texts[name] = text
        if ESCAPES.search(text):
            raise SystemExit(f"forbidden proof escape in {name}")
        names = tuple(DECL.findall(text))
        if names != spec["owned"]:
            raise SystemExit(f"declaration list mismatch in {name}: {names}")
        res["modules"][name] = {"source": f"Foundation/Rung0_Substrate/{name}.lean", "source_sha256": sha(raw),
                                "bytes": len(raw), "declarations": list(names)}
    targets = [f"Foundation.Rung0_Substrate.{n}" for n in MODULES]
    code, log, secs = run(["lake", "--no-cache", "build", *targets], 7200)
    res["build"] = {"returncode": code, "seconds": secs, "log_tail": log[-2000:]}
    if code != 0:
        out.write_text(json.dumps(res, indent=1, sort_keys=True))
        raise SystemExit("build failed")
    with tempfile.TemporaryDirectory() as td:
        ax = Path(td) / "Axioms.lean"
        lines = [f"import {t}" for t in targets]
        for name, spec in MODULES.items():
            lines += [f"#print axioms {spec['ns']}{t}" for t in spec["theorems"]]
        ax.write_text("\n".join(lines) + "\n")
        code, log, secs = run(["lake", "env", "lean", str(ax)], 3600)
        flat = log.replace("\n", " ")
        bases, ok = {}, code == 0
        for name, spec in MODULES.items():
            for t in spec["theorems"]:
                m = re.search(re.escape(spec["ns"] + t) + r"' depends on axioms: \[([^\]]*)\]", flat)
                b = sorted(x.strip() for x in m.group(1).split(",")) if m else None
                bases[f"{name}.{t}"] = b
                ok = ok and b is not None and set(b) <= BLESSED
        res["axioms"] = {"returncode": code, "bases": bases, "all_blessed": ok, "theorem_count": len(bases)}
        muts = {}
        for mname, (module, old, new) in MUTATIONS.items():
            text = texts[module]
            if text.count(old) != 1:
                raise SystemExit(f"mutation anchor not unique: {mname}")
            mp = Path(td) / f"{mname}.lean"
            mp.write_text(text.replace(old, new))
            code, log, secs = run(["lake", "env", "lean", str(mp)], 3600)
            muts[mname] = {"module": module, "returncode": code, "failed_as_required": code != 0, "seconds": secs,
                           "first_error": next((ln for ln in log.splitlines() if "error" in ln), "")[:300]}
        res["hostile_mutations"] = muts
    res["verdict"] = ("FORMAL_CHECK_PASS" if res["axioms"]["all_blessed"]
                      and all(v["failed_as_required"] for v in res["hostile_mutations"].values()) else "FORMAL_CHECK_FAIL")
    out.write_text(json.dumps(res, indent=1, sort_keys=True))
    print(json.dumps({"verdict": res["verdict"], "axioms_all_blessed": res["axioms"]["all_blessed"],
                      "theorems": res["axioms"]["theorem_count"],
                      "mutations": {k: v["failed_as_required"] for k, v in res["hostile_mutations"].items()}}))


if __name__ == "__main__":
    main()
