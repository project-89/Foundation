#!/usr/bin/env python3
"""
Lance Mutation Test for Module 62 (`Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface`)
========================================================================================

Compiles 1 unmutated Control and 5 physically broken Mutations in an isolated
`tempfile.TemporaryDirectory()` via `lake env lean <tmp.lean>` (zero junk files
left in the repository), verifying:

  - Control (unmutated Witness B): MUST PASS (exit 0)
  - Mutation 1 (n3 = 7 -> 6): tries to satisfy `h_str1` + Witness B -> MUST FAIL (exit != 0)
  - Mutation 2 (weyl_per_gen = 15 -> 16 with (3,7,5,1)): tries to build
    `ContinuumBridgeAssumptions` -> MUST FAIL (exit != 0)
  - Mutation 3 (xi_K = 213 -> 400 on Planck plateau V_0 = 1.116e-10): tries to
    prove reheating unitarity `lam_K * xi_K^2 < 1` -> MUST FAIL (exit != 0)
  - Mutation 4 (alpha_F = +0.01 -> -0.01): tries to satisfy `h_alphaF_pos` &
    negative void lensing -> MUST FAIL (exit != 0)
  - Mutation 5 (KP positive sign rho_Lambda = +(1/4) rho_m with R_trace = 0, rho_m > 0):
    tries to bypass exact GR trace -> MUST FAIL (exit != 0)

Also checks that every mutation rejection is a genuine kernel proof / tactic
failure (not an accidental syntax or missing-import error).

Emits JSON receipt to:
  `experiments/lattice_physics/results/lean_mutation_test_receipt.json`

Exits 0 iff Control PASSES AND all 5/5 mutations FAIL TO COMPILE with verified
proof-rejection diagnostics.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

FOUNDATION_ROOT = Path(__file__).resolve().parent.parent
RECEIPT_PATH = (
    FOUNDATION_ROOT
    / "experiments"
    / "lattice_physics"
    / "results"
    / "lean_mutation_test_receipt.json"
)

HEADER = """\
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface

open Foundation.Rung0 (capital)
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.GenerationUniquenessInflationUnitarityAndDarkEnergyClosure
  (voidLensingShift jordanKineticQs)

noncomputable section
"""

CASES = [
    {
        "id": "control_unmutated_witness_b",
        "kind": "control",
        "title": "Control (Unmutated Witness B)",
        "description": (
            "Instantiates canonical Rung-0 SubstrateSpec (r_4D=5, r_5D=7) and "
            "unmutated PDG-2024 witnessB_assumptions S, firing Theorems A-D end-to-end."
        ),
        "expected_compile": True,
        "code": HEADER
        + """
theorem control_witness_b_passes :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      let B := witnessB_assumptions S
      (B.n_generations = 3 ∧ B.n3 = 7 ∧ B.n8 = 5 ∧ B.n1 = 1) ∧
      B_obs B < bRatio B ∧
      B.lam_K * B.xi_K ^ 2 < 1 ∧
      (V0_plateau B) ^ ((1 : ℝ) / 4) < Lambda_unit_vac B ∧
      voidLensingShift (F_jordan B) < 0 ∧
      sigma_SI_portal B / sigma_v_portal B =
        4 * B.f_N ^ 2 * B.m_N_GeV ^ 4 / B.m_h_GeV ^ 4 ∧
      0 < delta_N_SC B := by
  obtain ⟨S, hr4, hr5, _, _, _, _, _, _, _⟩ := canonicalSubstrate_exists
  have h := witnessB_end_to_end_check S (1 / 10)
  dsimp only at h
  exact ⟨S, hr4, hr5, h.1.2.2.2.2.2.2.2.2, h.1.2.2.2.2.2.1,
    h.2.1.1, h.2.1.2.2.2.1, h.2.1.2.2.2.2.2.2.2.2.2,
    h.2.2.2.2.2.1, h.2.2.2.2.2.2⟩

end
""",
    },
    {
        "id": "mutation_1_n3_7_to_6",
        "kind": "mutation",
        "title": "Mutation 1 (n3 = 7 -> 6)",
        "description": (
            "Mutates Witness-B triplet count n3 from 7 to 6 while keeping (15, 3, _, 5, 1); "
            "tries to satisfy Str[1] = 0 (`h_str1`: 28 + 3*6 + 8*5 + 1 = 90)."
        ),
        "expected_compile": False,
        "code": HEADER
        + """
def mutated_n3_assumptions (S : SubstrateSpec) : ContinuumBridgeAssumptions S :=
  { witnessB_assumptions S with
    n3 := 6
    h_str1 := by dsimp [witnessB_assumptions]; norm_num }

end
""",
    },
    {
        "id": "mutation_2_weyl_15_to_16",
        "kind": "mutation",
        "title": "Mutation 2 (weyl_per_gen = 15 -> 16 with (3,7,5,1))",
        "description": (
            "Mutates weyl_per_gen from 15 to 16 (+3 nu_R) while keeping Witness-B (3,7,5,1); "
            "tries to satisfy `h_str1` (90 = 96)."
        ),
        "expected_compile": False,
        "code": HEADER
        + """
def mutated_weyl16_assumptions (S : SubstrateSpec) : ContinuumBridgeAssumptions S :=
  { witnessB_assumptions S with
    weyl_per_gen := 16
    h_str1 := by dsimp [witnessB_assumptions]; norm_num }

end
""",
    },
    {
        "id": "mutation_3_xiK_213_to_400",
        "kind": "mutation",
        "title": "Mutation 3 (xi_K = 213 -> 400 on Planck plateau)",
        "description": (
            "Mutates xi_K from 213 to 400 while holding Planck plateau V_0 = 1.116e-10 "
            "(lam_K = V_0 * 400^2); tries to prove reheating unitarity "
            "`lam_K * xi_K^2 < 1` and `(V0_plateau B)^(1/4) < Lambda_unit_vac B`."
        ),
        "expected_compile": False,
        "code": HEADER
        + """
def mutated_xi400_assumptions (S : SubstrateSpec) : ContinuumBridgeAssumptions S :=
  { witnessB_assumptions S with
    xi_K := 400
    lam_K := (1116 / (10 : ℝ) ^ 13) * (400 : ℝ) ^ 2
    h_xi_pos := by norm_num
    h_lam_pos := by positivity }

theorem mutated_xi400_unitarity_attempt (S : SubstrateSpec) :
    let B := mutated_xi400_assumptions S
    B.lam_K * B.xi_K ^ 2 < 1 ∧ (V0_plateau B) ^ ((1 : ℝ) / 4) < Lambda_unit_vac B := by
  dsimp only
  have h1 : (mutated_xi400_assumptions S).lam_K * (mutated_xi400_assumptions S).xi_K ^ 2 < 1 := by
    dsimp [mutated_xi400_assumptions]
    norm_num
  have h2 := (interface_inflation_unitarity_and_jordan_dark_energy S
    (mutated_xi400_assumptions S) 0).1.mpr h1
  exact ⟨h1, h2⟩

end
""",
    },
    {
        "id": "mutation_4_alphaF_pos_to_neg",
        "kind": "mutation",
        "title": "Mutation 4 (alpha_F = +0.01 -> -0.01)",
        "description": (
            "Mutates Jordan coupling alpha_F from +1/100 to -1/100; tries to satisfy "
            "`h_alphaF_pos` and negative cosmic-void lensing `voidLensingShift < 0`."
        ),
        "expected_compile": False,
        "code": HEADER
        + """
def mutated_alphaF_assumptions (S : SubstrateSpec) : ContinuumBridgeAssumptions S :=
  { witnessB_assumptions S with
    alpha_F := -(1 / 100 : ℝ)
    h_alphaF_pos := by norm_num }

theorem mutated_alphaF_void_lensing_attempt (S : SubstrateSpec) :
    voidLensingShift (F_jordan (mutated_alphaF_assumptions S)) < 0 :=
  (interface_inflation_unitarity_and_jordan_dark_energy S
    (mutated_alphaF_assumptions S) 0).2.2.2.2.2.2.1

end
""",
    },
    {
        "id": "mutation_5_kp_positive_sign",
        "kind": "mutation",
        "title": "Mutation 5 (KP positive sign rho_Lambda = +(1/4) rho_m)",
        "description": (
            "Attempts to bypass exact GR trace `einsteinTraceDustLambda` by claiming "
            "`R_trace = 0` at `rho_Lambda = +(1/4) * rho_m` with `kappa > 0, rho_m > 0`."
        ),
        "expected_compile": False,
        "code": HEADER
        + """
theorem mutated_kp_positive_sign_attempt :
    ∃ κ ρ_m : ℝ, 0 < κ ∧ 0 < ρ_m ∧
      einsteinTraceDustLambda κ ρ_m ((1 / 4 : ℝ) * ρ_m) = 0 := by
  refine ⟨1, 1, by norm_num, by norm_num, ?_⟩
  unfold einsteinTraceDustLambda
  norm_num

end
""",
    },
]

SYNTAX_OR_IMPORT_ERROR_MARKERS = (
    "unknown identifier",
    "unknown module",
    "unknown constant",
    "expected token",
    "invalid field",
    "unknown namespace",
)


def is_genuine_proof_rejection(output: str) -> bool:
    """Confirm that a non-zero exit came from a proof/typecheck failure, not a typo."""
    lower = output.lower()
    if any(marker in lower for marker in SYNTAX_OR_IMPORT_ERROR_MARKERS):
        return False
    proof_markers = (
        "unsolved goals",
        "tactic",
        "norm_num",
        "linarith",
        "omega",
        "type mismatch",
        "failed",
    )
    return any(marker in lower for marker in proof_markers)


def run_case(case: dict, tmp_dir: Path) -> dict:
    lean_file = tmp_dir / f"{case['id']}.lean"
    lean_file.write_text(case["code"], encoding="utf-8")

    t0 = time.monotonic()
    proc = subprocess.run(
        ["lake", "env", "lean", str(lean_file)],
        cwd=str(FOUNDATION_ROOT),
        capture_output=True,
        text=True,
    )
    elapsed = round(time.monotonic() - t0, 3)
    combined_output = (proc.stdout + "\n" + proc.stderr).strip()
    compiled = proc.returncode == 0

    if case["expected_compile"]:
        passed = compiled
        rejection_verified = None
    else:
        rejection_verified = (not compiled) and is_genuine_proof_rejection(combined_output)
        passed = rejection_verified

    excerpt_lines = [line for line in combined_output.splitlines() if line.strip()][:12]
    return {
        "id": case["id"],
        "kind": case["kind"],
        "title": case["title"],
        "description": case["description"],
        "expected_compile": case["expected_compile"],
        "actual_exit_code": proc.returncode,
        "compiled": compiled,
        "rejection_reason_verified": rejection_verified,
        "passed": passed,
        "elapsed_sec": elapsed,
        "output_excerpt": "\n".join(excerpt_lines),
    }


def main() -> int:
    toolchain_file = FOUNDATION_ROOT / "lean-toolchain"
    lean_toolchain = (
        toolchain_file.read_text(encoding="utf-8").strip()
        if toolchain_file.exists()
        else "unknown"
    )

    results = []
    with tempfile.TemporaryDirectory(prefix="lean_mutation_test_") as tmp:
        tmp_dir = Path(tmp)
        for case in CASES:
            res = run_case(case, tmp_dir)
            results.append(res)
            status_tag = "PASS" if res["passed"] else "FAIL"
            outcome = "COMPILED (exit 0)" if res["compiled"] else f"REJECTED (exit {res['actual_exit_code']})"
            print(f"[{status_tag}] {res['title']}: {outcome} ({res['elapsed_sec']}s)")
            if not res["passed"]:
                print(f"       Output: {res['output_excerpt']}")

    control_results = [r for r in results if r["kind"] == "control"]
    mutation_results = [r for r in results if r["kind"] == "mutation"]

    control_passed = all(r["passed"] for r in control_results)
    mutations_rejected = sum(1 for r in mutation_results if r["passed"])
    mutations_total = len(mutation_results)
    all_passed = control_passed and (mutations_rejected == mutations_total)

    receipt = {
        "suite": "lance_mutation_test_module62",
        "module": "Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface",
        "lean_toolchain": lean_toolchain,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "control_passed": control_passed,
            "mutations_rejected": mutations_rejected,
            "mutations_total": mutations_total,
            "all_passed": all_passed,
        },
        "cases": results,
    }

    RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    RECEIPT_PATH.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")

    print(
        f"\nSUMMARY: Control={'PASS' if control_passed else 'FAIL'} | "
        f"Mutations Rejected={mutations_rejected}/{mutations_total} | "
        f"Overall={'PASS' if all_passed else 'FAIL'}"
    )
    print(f"Receipt written to: {RECEIPT_PATH.relative_to(FOUNDATION_ROOT)}")
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
