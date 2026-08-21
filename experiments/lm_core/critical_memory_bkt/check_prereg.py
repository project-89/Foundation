#!/usr/bin/env python3
"""Fail-closed structural check for the unexecuted joint BKT/memory preregistration.

This checker validates the frozen design surface.  It does not run the experiment, certify the
physics, or authorize execution.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREREG = HERE / "joint_prereg.json"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"PREREG CHECK FAILED: {message}")


def main() -> None:
    raw = PREREG.read_bytes()
    data = json.loads(raw)

    require(
        data["schema_version"] == "critical-memory-bkt-joint-prereg-v1",
        "unexpected schema version",
    )
    require(data["status"] == "DRAFT_UNEXECUTED", "status must remain unexecuted")
    require(data["execution_authorized"] is False, "execution must not be authorized")
    require(
        data["frozen_by_commit_before_execution"] is True,
        "a commit freeze must precede any future run",
    )
    require(
        set(data["hypothesis_bindings"])
        == {"LMHYP-0006", "LMHYP-0020", "LMHYP-0021"},
        "hypothesis bindings changed",
    )

    cohort = data["fresh_cohort"]
    require(len(cohort["sizes_L"]) >= 5, "finite-size ladder needs at least five sizes")
    require(cohort["sizes_L"] == sorted(set(cohort["sizes_L"])), "sizes must be unique and sorted")
    require(len(cohort["seeds"]) >= 4, "fresh cohort needs at least four seeds")
    require(
        set(cohort["seeds"]).isdisjoint(cohort["excluded_prior_seeds"]),
        "fresh seeds overlap the prior cohort",
    )
    require(cohort["ordered_and_disordered_initializations"] is True, "paired starts required")
    require(cohort["production_samples"] >= 12000, "production record was shortened")

    physical = data["physical_object"]
    require(physical["noise_D"] == 1.0, "D must remain frozen at one")
    require(
        "adjudication only" in physical["comparison_value_role"],
        "two over pi leaked out of adjudication",
    )

    same_chain = data["same_chain_contract"]
    required_observables = {
        "G_L(r)",
        "C_L(t)",
        "tau_q(L)",
        "helicity",
        "energy",
        "vortex_density",
        "global_order_r",
    }
    require(same_chain["required"] is True, "same-chain contract disabled")
    require(
        set(same_chain["observables_from_identical_admitted_samples"])
        == required_observables,
        "same-chain observable set changed",
    )
    require(same_chain["coupled_censoring"] is True, "censoring must be coupled across channels")

    spatial = data["spatial_channel"]
    temporal = data["temporal_channel"]
    require(spatial["all_amplitudes_free"] is True, "spatial amplitude must be free")
    require(spatial["classification"]["delta_aicc_min"] >= 6, "spatial model gate weakened")
    require("unbiased" in temporal["estimator"], "temporal estimator must remain unbiased")
    require("no padding zeros" in temporal["estimator"], "temporal zero-padding guard missing")
    require(temporal["classification"]["delta_aicc_min"] >= 6, "temporal model gate weakened")
    require(
        temporal["bidirectional_calibration"]["required_before_unblinding"] is True,
        "calibration must precede unblinding",
    )

    relaxation = data["relaxation_channel"]
    require(len(relaxation["crossing_levels_q"]) >= 3, "need at least three tau crossing levels")
    require(
        math.isclose(relaxation["crossing_levels_q"][-1], math.exp(-1), rel_tol=0, abs_tol=1e-15),
        "the e^-1 crossing changed",
    )
    require("right-censored" in relaxation["absent_crossing"], "absent crossings must be censored")
    require(relaxation["forbid_cap_imputation"] is True, "record-cap imputation is forbidden")
    require(relaxation["minimum_sizes_for_z"] >= 3, "z minimum-size gate weakened")

    scaling = data["dynamic_scaling_test"]
    require(scaling["relation"] == "alpha = eta / z", "dynamic relation changed")
    require("never imposed" in scaling["status"], "dynamic relation must be tested, not imposed")
    require(scaling["same_beta_required"] is True, "spatial-temporal colocation was dropped")

    helicity = data["helicity_channel"]
    require(
        set(helicity["free_parameters"]) == {"Acrit", "C", "S", "Q", "beta_c"},
        "helicity fit parameters must all remain free",
    )
    require("0.636" not in helicity["primary_free_amplitude_surface"], "universal value leaked into fit")
    require(
        "only after fitting" in helicity["comparison_to_two_over_pi"],
        "universal-value comparison moved into the fit",
    )
    require(
        any(abs(x - 0.8) < 1e-12 for x in helicity["anti_smuggling_synthetic_amplitudes"]),
        "anti-smuggling nonuniversal amplitude control missing",
    )

    gates = data["stationarity_and_censoring"]
    require(
        set(gates["diagnostics"])
        == {"energy", "vortex_density", "helicity", "global_order_r"},
        "stationarity diagnostic set changed",
    )
    require(gates["rank_normalized_rhat_max"] <= 1.05, "R-hat gate weakened")
    require(gates["bulk_ess_min"] >= 400, "ESS gate weakened")
    require(gates["minimum_admitted_seeds_per_cell"] >= 3, "seed censor gate weakened")

    controls = data["off_critical_controls"]
    require(set(controls["hot_betas"]).issubset(cohort["betas"]), "hot controls absent from beta grid")
    require(set(controls["cold_betas"]).issubset(cohort["betas"]), "cold controls absent from beta grid")
    require(
        controls["control_outcomes_are_reported_not_relabelled"] is True,
        "control failures must not be relabelled",
    )

    adjudication = data["adjudication"]
    expected_tokens = [
        "INVALID",
        "Z-CENSORED",
        "JOINT-CONFIRMED",
        "SPATIAL-ONLY",
        "TEMPORAL-ONLY",
        "HELICITY-ONLY",
        "NULL",
        "PARTIAL",
    ]
    require(adjudication["decision_order"] == expected_tokens, "decision priority changed")
    require(set(adjudication["definitions"]) == set(expected_tokens), "token definitions incomplete")
    require(adjudication["tokens_mutually_exclusive_by_priority"] is True, "tokens must be exclusive")
    require(adjudication["no_posthoc_threshold_changes"] is True, "post-hoc threshold changes forbidden")

    forbidden = " ".join(data["claim_ceiling"]["forbids"])
    require("protected memory" in forbidden, "semantic/protected-memory ceiling missing")
    require("unbounded capacity" in forbidden, "finite-capacity ceiling missing")

    digest = hashlib.sha256(raw).hexdigest()
    print("PREREG CHECK PASSED")
    print(f"path={PREREG}")
    print(f"sha256={digest}")
    print("execution_authorized=false")


if __name__ == "__main__":
    main()
