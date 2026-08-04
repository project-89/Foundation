from __future__ import annotations

import copy
import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

from adapters.u1_body import (  # noqa: E402
    BINDING_PATH,
    U1FormulaAdapter,
    U1FormulaError,
    kuramoto_energy,
    kuramoto_gradient,
    runtime_drift,
    runtime_to_energy_coupling,
    symmetric_part,
    verify_formal_binding,
)


class U1FormulaAdapterTests(unittest.TestCase):
    def test_formal_binding_resolves_exact_bytes(self) -> None:
        binding = verify_formal_binding()
        self.assertEqual(binding["adapter_id"], "lm-core-u1-formula-v1")
        self.assertEqual(len(binding["formal_basis"]), 3)
        adapter = U1FormulaAdapter()
        self.assertEqual(len(adapter.identity()["adapter_sha256"]), 64)
        self.assertEqual(len(BINDING_PATH.read_bytes()), BINDING_PATH.stat().st_size)

    def test_two_site_bridge_has_correct_sign_and_factor(self) -> None:
        phase = np.array([math.pi / 2.0, 0.0], dtype=np.float64)
        runtime = np.array([[0.0, 2.0], [2.0, 0.0]], dtype=np.float64)
        energy_coupling = runtime_to_energy_coupling(runtime, 2)
        np.testing.assert_array_equal(energy_coupling, runtime / 2.0)
        gradient = kuramoto_gradient(phase, energy_coupling)
        drift = runtime_drift(phase, runtime)
        np.testing.assert_allclose(drift, -gradient, rtol=0.0, atol=2e-15)
        np.testing.assert_allclose(drift, np.array([-2.0, 2.0]), rtol=0.0, atol=2e-15)
        self.assertAlmostEqual(float(np.sum(drift)), 0.0, places=15)

    def test_factor_two_mutant_is_killed(self) -> None:
        phase = np.array([math.pi / 2.0, 0.0])
        runtime = np.array([[0.0, 2.0], [2.0, 0.0]])
        correct = -kuramoto_gradient(phase, runtime_to_energy_coupling(runtime, 2))
        mutant = -kuramoto_gradient(phase, runtime)
        np.testing.assert_allclose(mutant, 2.0 * correct, rtol=0.0, atol=2e-15)
        self.assertFalse(np.allclose(mutant, runtime_drift(phase, runtime), rtol=0.0, atol=1e-12))

    def test_sign_mutant_is_killed(self) -> None:
        phase = np.array([math.pi / 2.0, 0.0])
        runtime = np.array([[0.0, 2.0], [2.0, 0.0]])
        sign_mutant = np.sum(runtime * np.sin(phase[:, None] - phase[None, :]), axis=1)
        correct = runtime_drift(phase, runtime)
        np.testing.assert_allclose(sign_mutant, -correct, rtol=0.0, atol=2e-15)
        self.assertFalse(np.allclose(sign_mutant, correct, rtol=0.0, atol=1e-12))

    def test_symmetric_part_is_the_only_energy_and_gradient_channel(self) -> None:
        rng = np.random.Generator(np.random.PCG64DXSM(1729))
        phase = rng.normal(size=7)
        base = rng.normal(size=(7, 7))
        skew_seed = rng.normal(size=(7, 7))
        skew = skew_seed - skew_seed.T
        np.testing.assert_allclose(
            kuramoto_energy(phase, base + skew),
            kuramoto_energy(phase, symmetric_part(base)),
            rtol=0.0,
            atol=2e-14,
        )
        np.testing.assert_allclose(
            kuramoto_gradient(phase, base + skew),
            kuramoto_gradient(phase, symmetric_part(base)),
            rtol=0.0,
            atol=2e-14,
        )

    def test_global_phase_shift_is_invariant(self) -> None:
        rng = np.random.Generator(np.random.PCG64DXSM(3253))
        phase = rng.normal(size=6)
        coupling = rng.normal(size=(6, 6))
        shifted = phase + 7.25
        self.assertAlmostEqual(
            kuramoto_energy(phase, coupling), kuramoto_energy(shifted, coupling), places=13
        )
        np.testing.assert_allclose(
            kuramoto_gradient(phase, coupling),
            kuramoto_gradient(shifted, coupling),
            rtol=0.0,
            atol=2e-14,
        )

    def test_directional_derivative_matches_gradient(self) -> None:
        rng = np.random.Generator(np.random.PCG64DXSM(7919))
        phase = rng.normal(size=5)
        coupling = rng.normal(size=(5, 5))
        direction = rng.normal(size=5)
        direction /= np.linalg.norm(direction)
        exact = float(np.dot(kuramoto_gradient(phase, coupling), direction))
        errors = []
        for step in (1e-2, 1e-3, 1e-4, 1e-5):
            numerical = (
                kuramoto_energy(phase + step * direction, coupling)
                - kuramoto_energy(phase - step * direction, coupling)
            ) / (2.0 * step)
            errors.append(abs(numerical - exact))
        self.assertLess(errors[-1], 2e-9)
        self.assertLess(errors[-1], errors[0] / 1000.0)

    def test_scalar_loop_oracle_matches_vectorized_formulas(self) -> None:
        rng = np.random.Generator(np.random.PCG64DXSM(104729))
        phase = rng.normal(size=4)
        coupling = rng.normal(size=(4, 4))
        energy = 0.0
        gradient = np.zeros(4)
        for i in range(4):
            for j in range(4):
                energy -= coupling[i, j] * math.cos(phase[i] - phase[j])
                term = coupling[i, j] * math.sin(phase[i] - phase[j])
                gradient[i] += term
                gradient[j] -= term
        self.assertAlmostEqual(kuramoto_energy(phase, coupling), energy, places=14)
        np.testing.assert_allclose(kuramoto_gradient(phase, coupling), gradient, rtol=0.0, atol=2e-15)

    def test_runtime_inputs_fail_closed(self) -> None:
        phase = np.array([0.0, 1.0])
        failures = (
            np.ones((2, 3)),
            np.array([[0.0, 1.0], [2.0, 0.0]]),
            np.array([[0.0, -1.0], [-1.0, 0.0]]),
            np.array([[0.0, math.nan], [math.nan, 0.0]]),
            np.array([[0.0 + 0.0j, 1.0 + 2.0j], [1.0 - 2.0j, 0.0 + 0.0j]]),
            np.array([[False, True], [True, False]]),
            np.array([["0", "1"], ["1", "0"]]),
        )
        for value in failures:
            with self.subTest(value=value), self.assertRaises(U1FormulaError):
                runtime_drift(phase, value)
        with self.assertRaises(U1FormulaError):
            runtime_drift(np.array([0.0, math.inf]), np.eye(2))
        with self.assertRaises(U1FormulaError):
            runtime_drift(np.array([False, True]), np.eye(2))
        with self.assertRaises(U1FormulaError):
            runtime_drift([False, 0.0], np.eye(2))
        with self.assertRaises(U1FormulaError):
            runtime_drift(phase, [[False, 1.0], [1.0, False]])
        with self.assertRaises(U1FormulaError):
            runtime_drift(
                phase,
                [[0.0, 2**53 + 1], [float(2**53), 0.0]],
            )
        with self.assertRaises(U1FormulaError):
            kuramoto_energy(np.zeros(2), np.full((2, 2), 1e308))
        with self.assertRaises(U1FormulaError):
            symmetric_part(np.full((2, 2), 1e308))
        with self.assertRaises(U1FormulaError):
            runtime_drift(
                phase,
                np.array([[0, 2**53], [2**53 + 1, 0]], dtype=np.int64),
            )
        for invalid_n in (1.0, True, 0, -1):
            with self.subTest(invalid_n=invalid_n), self.assertRaises(U1FormulaError):
                runtime_to_energy_coupling(np.eye(1), invalid_n)

    def test_binding_mutations_are_rejected_without_touching_source(self) -> None:
        original = BINDING_PATH.read_bytes()
        parsed = json.loads(original)
        mutations = []
        for mutate in (
            lambda value: value.update({"claim_id": "LM-MOUTH-LEARNED"}),
            lambda value: value.update({"rung_ids": ["MOUTH-1", "PI-1"]}),
            lambda value: value.update({"known_boundaries": []}),
            lambda value: value["formal_basis"][0]["declarations"].append(
                "Foundation.Rung0.nonexistent"
            ),
            lambda value: value["formal_basis"][0].update({"sha256": "0" * 64}),
            lambda value: value.update({"schema_version": True}),
            lambda value: value["formal_basis"][0].update({"bytes": 10600.0}),
        ):
            mutant = copy.deepcopy(parsed)
            mutate(mutant)
            mutations.append(mutant)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "binding.json"
            for index, mutant in enumerate(mutations):
                with self.subTest(index=index):
                    path.write_text(json.dumps(mutant), encoding="utf-8")
                    with self.assertRaises(U1FormulaError):
                        verify_formal_binding(path)
        self.assertEqual(BINDING_PATH.read_bytes(), original)

    def test_adapter_exposes_no_step_or_solver(self) -> None:
        adapter = U1FormulaAdapter()
        for forbidden in ("step", "settle", "integrate", "train", "run"):
            self.assertFalse(hasattr(adapter, forbidden), forbidden)


if __name__ == "__main__":
    unittest.main()
