from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import common
import model
import runner
import validate_results


class V4RunnerSyntheticTests(unittest.TestCase):
    def test_governance_check_uses_policy_bound_foundationctl_router(self) -> None:
        work_id = "lmw2-" + "1" * 32
        object_sha = "2" * 64
        checked = {
            "object_sha256": object_sha,
            "projection": {"blockers": [], "stage": "complete"},
            "verdict": "PASS",
            "work_id": work_id,
        }
        completed = __import__("subprocess").CompletedProcess(
            args=[],
            returncode=0,
            stdout=json.dumps(checked).encode(),
            stderr=b"",
        )
        common._ROUTER_WORK_CHECK_CACHE.clear()
        with mock.patch.object(common.subprocess, "run", return_value=completed) as invoked:
            observed = common._check_work_via_foundationctl(work_id, object_sha=object_sha)
            self.assertEqual(observed, checked)
            self.assertEqual(
                invoked.call_args.args[0],
                [
                    str(common.ROOT / "foundationctl"),
                    "lm-work-object-check",
                    "--work",
                    work_id,
                    "--object-sha",
                    object_sha,
                ],
            )
            self.assertEqual(
                common._check_work_via_foundationctl(work_id, object_sha=object_sha),
                checked,
            )
            self.assertEqual(invoked.call_count, 1)
        common._ROUTER_WORK_CHECK_CACHE.clear()

    def test_engineering_authority_discovers_decision_before_targeted_check(self) -> None:
        work_id = "lmw2-" + "3" * 32
        work_sha = "4" * 64
        candidate_sha = "5" * 64
        decision_sha = "6" * 64
        authorization_relative = "experiments/lm_core/authorization/test-envelope.json"
        authorization_raw = b"test-envelope\n"
        candidate_path = (
            common.ROOT
            / "program/living_mind/work_objects"
            / work_id
            / "candidate"
            / f"{candidate_sha}.json"
        )
        candidate = {
            "content_inventory": [{
                "bytes": len(authorization_raw),
                "path": authorization_relative,
                "sha256": common.sha256_bytes(authorization_raw),
            }],
            "object_sha256": candidate_sha,
            "work_id": work_id,
            "work_spec_sha256": work_sha,
        }
        work = {"object_sha256": work_sha, "work_id": work_id}
        decision = {"object_sha256": decision_sha, "work_id": work_id}
        checked = {
            "object_sha256": None,
            "projection": {"launch_context": {"decision_sha256": decision_sha}},
            "verdict": "PASS",
            "work_id": work_id,
        }

        def governed_object(_path, expected_type, _expected_sha):
            return {"candidate": candidate, "work_spec": work, "decision": decision}[expected_type]

        with (
            mock.patch.object(common.Path, "glob", return_value=[candidate_path]),
            mock.patch.object(common, "load_json", return_value=candidate),
            mock.patch.object(common, "_validate_governance_object", side_effect=governed_object),
            mock.patch.object(common, "_check_work_via_foundationctl", return_value=checked) as routed,
            mock.patch.object(common, "_validate_engineering_authority_records") as validated,
        ):
            observed = common._discover_engineering_authority(
                authorization_relative,
                authorization_raw,
                {"envelope_sha256": "7" * 64},
            )
        self.assertEqual(observed, (work, candidate, decision))
        routed.assert_called_once_with(work_id)
        validated.assert_called_once_with(
            authorization_relative,
            authorization_raw,
            {"envelope_sha256": "7" * 64},
            work,
            candidate,
            decision,
        )

    def test_static_contract_and_all_hostile_mutants(self) -> None:
        receipt = common.validate_static_contract(hostile=True)
        self.assertEqual(receipt["manifest_rows"], 28824)
        self.assertEqual(receipt["hostile_mutants_rejected"], 36)
        self.assertFalse(receipt["scientific_seed_instantiated"])

    def test_pcg64_state_hash_uses_lossless_u128_hex(self) -> None:
        import numpy as np

        state = np.random.Generator(np.random.PCG64(17)).bit_generator.state
        digest = common.pcg64_state_sha256(state)
        self.assertRegex(digest, r"^[0-9a-f]{64}$")
        changed = json.loads(json.dumps(state))
        changed["state"]["state"] += 1
        self.assertNotEqual(digest, common.pcg64_state_sha256(changed))

    def test_slot_permutation_is_exact_involution(self) -> None:
        import numpy as np

        vector = np.arange(32, dtype=np.float64)
        matrix = np.arange(1024, dtype=np.float64).reshape((32, 32))
        self.assertTrue(np.array_equal(model.slot_swap_vector(model.slot_swap_vector(vector)), vector))
        self.assertTrue(np.array_equal(model.slot_swap_matrix(model.slot_swap_matrix(matrix)), matrix))

    def test_reciprocity_sentinel_is_one_ulp_and_fails(self) -> None:
        import numpy as np

        matrix = np.zeros((32, 32), dtype=np.float64)
        self.assertTrue(model.exact_reciprocity(matrix))
        matrix[0, 16] = np.nextafter(matrix[0, 16], np.inf)
        self.assertFalse(model.exact_reciprocity(matrix))

    def test_sign_test_keeps_zero_on_failure_side(self) -> None:
        differences = [1.0] * 13 + [0.0] * 11
        successes, numerator, p_value = validate_results.exact_sign_p(differences)
        self.assertEqual(successes, 13)
        self.assertEqual(numerator, sum(__import__("math").comb(24, k) for k in range(13, 25)))
        self.assertEqual(p_value, numerator / (1 << 24))

    def test_scientific_mode_rejects_before_creating_output_without_authority(self) -> None:
        with tempfile.TemporaryDirectory(prefix="v4-no-authority-") as temporary:
            output = Path(temporary) / "scientific-output"
            exit_code = runner.main(["--scientific", "--out-dir", str(output)])
            self.assertEqual(exit_code, 2)
            self.assertFalse(output.exists())

    def test_fabricated_authorization_rejects_before_output_creation(self) -> None:
        with tempfile.TemporaryDirectory(prefix="v4-fabricated-authority-") as temporary:
            authority = Path(temporary) / "fabricated.json"
            authority.write_bytes(b"{}\n")
            output = Path(temporary) / "scientific-output"
            exit_code = runner.main(
                [
                    "--scientific",
                    "--authorization",
                    str(authority),
                    "--authorization-sha256",
                    common.sha256_bytes(authority.read_bytes()),
                    "--out-dir",
                    str(output),
                ]
            )
            self.assertEqual(exit_code, 2)
            self.assertFalse(output.exists())

    def test_engineering_envelope_rejects_circular_self_reference(self) -> None:
        with self.assertRaisesRegex(common.V4Error, "circular future authority"):
            common._validate_engineering_envelope(
                {"decision_sha256": "0" * 64}
            )
        launch = common.ScientificLaunch(
            engineering_decision_sha256="1" * 64,
            scientific_display_id="LMEXP_EP_V4_SCIENTIFIC_001",
            lease_id="ep-v4-" + "2" * 64,
            nonce="2" * 64,
            not_before_utc="2026-08-21T00:00:00Z",
            expires_at_utc="2026-08-22T00:00:00Z",
        )
        argv = common._expected_scientific_argv(
            launch,
            "experiments/lm_core/authorization/envelope.json",
            "3" * 64,
            common.OUTPUT_ROOT_RELATIVE + "/" + launch.nonce,
        )
        self.assertFalse(any("SCIENTIFIC_WORK_ID" in token for token in argv))
        self.assertFalse(any("SCIENTIFIC_WORK_SPEC_SHA256" in token for token in argv))

    def test_launch_rejects_wrong_engineering_decision(self) -> None:
        launch = common.ScientificLaunch(
            engineering_decision_sha256="1" * 64,
            scientific_display_id="LMEXP_EP_V4_SCIENTIFIC_001",
            lease_id="ep-v4-" + "4" * 64,
            nonce="4" * 64,
            not_before_utc="2026-08-21T00:00:00Z",
            expires_at_utc="2026-08-22T00:00:00Z",
        )
        with self.assertRaisesRegex(common.V4Error, "wrong engineering Decision"):
            common._validate_launch_identity(
                launch,
                {"object_sha256": "5" * 64},
                {
                    "display_id": launch.scientific_display_id,
                },
            )

    def test_launch_rejects_wrong_scientific_work_spec(self) -> None:
        launch = common.ScientificLaunch(
            engineering_decision_sha256="1" * 64,
            scientific_display_id="LMEXP_EP_V4_SCIENTIFIC_001",
            lease_id="ep-v4-" + "4" * 64,
            nonce="4" * 64,
            not_before_utc="2026-08-21T00:00:00Z",
            expires_at_utc="2026-08-22T00:00:00Z",
        )
        with self.assertRaisesRegex(common.V4Error, "wrong scientific WorkSpec display ID"):
            common._validate_launch_identity(
                launch,
                {"object_sha256": launch.engineering_decision_sha256},
                {"display_id": "LMEXP_EP_V4_SCIENTIFIC_WRONG"},
            )

    def test_seed_row_receipt_uses_lossless_jcs_safe_u63(self) -> None:
        u63 = (2**63) - 1
        row = {"row_id": "synthetic/u63/max", "u63": u63}
        with self.assertRaisesRegex(common.V4Error, "exact binary64 range"):
            common.jcs_bytes(row)

        preimage = model.seed_row_receipt_preimage(row)
        self.assertEqual(preimage, {"row_id": row["row_id"], "u63": str(u63)})
        self.assertEqual(int(preimage["u63"]), u63)
        self.assertEqual(
            model.seed_row_receipt_sha256(row),
            common.jcs_sha256(preimage),
        )

        frozen_rows = [
            common.parse_json_bytes(line, "frozen seed row")
            for line in common.MANIFEST_PATH.read_bytes().splitlines()
        ]
        self.assertTrue(any(frozen["u63"] > (2**53) - 1 for frozen in frozen_rows))
        for frozen in frozen_rows:
            encoded = model.seed_row_receipt_preimage(frozen)
            self.assertEqual(int(encoded["u63"]), frozen["u63"])
            self.assertEqual(model.seed_row_receipt_sha256(frozen), common.jcs_sha256(encoded))

        for unsafe in (float(u63), str(u63), True, -1, 2**63):
            with self.subTest(unsafe=repr(unsafe)):
                with self.assertRaisesRegex(common.V4Error, "unsigned 63-bit integer"):
                    model.seed_row_receipt_preimage({"row_id": row["row_id"], "u63": unsafe})

    def test_one_shot_lease_rejects_replay(self) -> None:
        with tempfile.TemporaryDirectory(prefix="v4-lease-replay-") as temporary:
            root = Path(temporary)
            nonce = "7" * 64
            value = {
                "authorization_id": "synthetic-envelope",
                "engineering_work_id": "lmw2-" + "1" * 32,
                "engineering_work_spec_sha256": "2" * 64,
                "work_id": "lmw2-" + "3" * 32,
                "work_spec_sha256": "4" * 64,
                "decision_sha256": "5" * 64,
                "lease": {
                    "lease_id": f"ep-v4-{nonce}",
                    "nonce": nonce,
                    "output_directory": "synthetic-output",
                    "lease_claim_path": "synthetic-lease.json",
                },
                "bindings": {"seed_manifest_sha256": "6" * 64},
            }
            authorization = common.Authorization(
                path=root / "synthetic-envelope.json",
                sha256="8" * 64,
                value=value,
                work_spec={},
                decision={},
                output_path=root / "synthetic-output",
                lease_claim_path=root / "synthetic-lease.json",
            )
            first = common.consume_lease(authorization)
            self.assertEqual(first["lease_nonce"], nonce)
            with self.assertRaisesRegex(common.V4Error, "one-shot lease cannot be consumed"):
                common.consume_lease(authorization)

    def test_scientific_seed_bank_refuses_non_authorization(self) -> None:
        with tempfile.TemporaryDirectory(prefix="v4-fake-seed-bank-") as temporary:
            store = common.AppendOnlyStore(Path(temporary) / "output", 1024 * 1024)
            with self.assertRaises(common.V4Error):
                model.ScientificSeedBank(None, {}, store)  # type: ignore[arg-type]

    def test_scientific_seed_bank_requires_exact_v2_lease_receipt(self) -> None:
        import numpy as np

        with tempfile.TemporaryDirectory(prefix="v4-v2-lease-receipt-") as temporary:
            root = Path(temporary)
            manifest = root / "seed-manifest.jsonl"
            row = {
                "counter": 0,
                "draw_count": 1,
                "draw_distribution": "standard_normal_float64",
                "namespace": "synthetic-v2-lease-contract",
                "owner": "SHARED",
                "role": "contract_probe",
                "row_id": "synthetic/v2-lease/0",
                "schema": "two-slot-delay-covariance-v4-seed-row-v1",
                "scope": "UNIT_SHARED",
                "u63": 17,
                "unit": 0,
            }
            manifest_raw = common.jcs_bytes(row) + b"\n"
            manifest.write_bytes(manifest_raw)
            nonce = "7" * 64
            value = {
                "authorization_id": "synthetic-envelope",
                "engineering_work_id": "lmw2-" + "1" * 32,
                "engineering_work_spec_sha256": "2" * 64,
                "work_id": "lmw2-" + "3" * 32,
                "work_spec_sha256": "4" * 64,
                "decision_sha256": "5" * 64,
                "lease": {
                    "lease_id": f"ep-v4-{nonce}",
                    "nonce": nonce,
                    "output_directory": "synthetic-output",
                    "lease_claim_path": str(root / "synthetic-lease.json"),
                },
                "bindings": {
                    "seed_manifest_sha256": common.sha256_bytes(manifest_raw),
                    "seed_manifest_rows": 1,
                },
            }
            authorization = common.Authorization(
                path=root / "synthetic-envelope.json",
                sha256="8" * 64,
                value=value,
                work_spec={},
                decision={},
                output_path=root / "synthetic-output",
                lease_claim_path=root / "synthetic-lease.json",
            )
            consumed = common.consume_lease(authorization)
            store = common.AppendOnlyStore(root / "output", 1024 * 1024)
            with (
                mock.patch.object(model, "MANIFEST_PATH", manifest),
                mock.patch.object(
                    np.random,
                    "PCG64",
                    side_effect=AssertionError("scientific RNG instantiated"),
                ),
            ):
                bank = model.ScientificSeedBank(authorization, consumed, store)
                self.assertEqual(set(bank.rows), {row["row_id"]})
                self.assertEqual(bank.consumed, {})

                obsolete = dict(consumed)
                obsolete["decision_sha256"] = obsolete.pop(
                    "engineering_decision_sha256"
                )
                structural_mutants = [
                    obsolete,
                    {key: value for key, value in consumed.items() if key != "lease_nonce"},
                    {**consumed, "unexpected": "field"},
                ]
                for mutant in structural_mutants:
                    with self.assertRaisesRegex(common.V4Error, "lease receipt fields drifted"):
                        model.ScientificSeedBank(authorization, mutant, store)

                for key in (
                    "engineering_decision_sha256",
                    "engineering_work_id",
                    "engineering_work_spec_sha256",
                    "lease_nonce",
                ):
                    mutant = dict(consumed)
                    mutant[key] = "wrong"
                    with self.assertRaisesRegex(
                        common.V4Error,
                        "lease receipt fields differ from the consumed authority",
                    ):
                        model.ScientificSeedBank(authorization, mutant, store)

    def test_synthetic_runs_are_byte_deterministic_and_seed_disjoint(self) -> None:
        with tempfile.TemporaryDirectory(prefix="v4-synthetic-test-") as temporary:
            first = Path(temporary) / "first-synthetic"
            second = Path(temporary) / "second-synthetic"
            result_a = runner.synthetic_self_test(first)
            result_b = runner.synthetic_self_test(second)
            self.assertEqual(result_a, result_b)
            self.assertFalse(result_a["scientific_execution_performed"])
            self.assertFalse(result_a["scientific_seed_instantiated"])
            self.assertEqual(result_a["scientific_unit_ids"], [])
            self.assertEqual(result_a["runtime_hostile_attacks_rejected"], 20)
            self.assertEqual(result_a["runner_seed_plan_rows"], 28824)
            self.assertRegex(result_a["runner_seed_plan_sha256"], r"^[0-9a-f]{64}$")
            self.assertEqual(result_a["sealed_chunk_index"]["path"], "chunk-index.jsonl")
            self.assertEqual((first / "chunk-index.jsonl").stat().st_mode & 0o222, 0)
            self.assertEqual(
                tuple(result_a["runtime_hostile_attack_ids"]),
                runner.RUNTIME_HOSTILE_ATTACK_IDS,
            )

            def inventory(root: Path) -> dict[str, bytes]:
                return {
                    path.relative_to(root).as_posix(): path.read_bytes()
                    for path in root.rglob("*")
                    if path.is_file()
                }

            self.assertEqual(inventory(first), inventory(second))

    def test_array_envelopes_round_trip_and_reject_negative_zero(self) -> None:
        import numpy as np

        value = np.arange(12, dtype=np.float64).reshape((3, 4))
        payload = common.f64le_bytes(value)
        shape, raw = common.parse_f64le(payload)
        self.assertEqual(shape, (3, 4))
        self.assertTrue(np.array_equal(np.frombuffer(raw, dtype="<f8").reshape(shape), value))
        with self.assertRaises(common.V4Error):
            common.f64le_bytes(np.asarray([-0.0], dtype=np.float64))

    def test_blob_identity_allows_distinct_semantic_kinds_for_identical_bytes(self) -> None:
        with tempfile.TemporaryDirectory(prefix="v4-synthetic-dedup-") as temporary:
            store = common.AppendOnlyStore(Path(temporary) / "synthetic-store", 1024 * 1024)
            first = store.put_blob(b"same bytes", kind="synthetic-before")
            second = store.put_blob(b"same bytes", kind="synthetic-after")
            self.assertEqual(
                {key: first[key] for key in ("path", "sha256", "bytes")},
                {key: second[key] for key in ("path", "sha256", "bytes")},
            )
            self.assertNotEqual(first["kind"], second["kind"])
            self.assertEqual(common.verify_blob(store.root, first), b"same bytes")
            self.assertEqual(common.verify_blob(store.root, second), b"same bytes")

    def test_validator_replays_direct_query_trajectory(self) -> None:
        import numpy as np

        freeze = common.validate_static_contract(hostile=False)["freeze"]
        arm = next(row for row in freeze["arms"] if row["id"] == "V4_H_FWD")
        student = freeze["operational_dynamics"]["student"]
        generator = np.random.Generator(np.random.PCG64(8001))
        codes = model.codebook_from_offsets(generator.uniform(0.0, 2.0 * np.pi, 10))
        initial = generator.uniform(0.0, 2.0 * np.pi, 32)
        noise = generator.standard_normal(student["query_steps"] * 32)
        teacher_noise = generator.uniform(0.0, 2.0 * np.pi, 10)
        coupling = np.zeros((32, 32), dtype=np.float64)
        terminal, samples = model.student_langevin(
            initial,
            coupling,
            noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=codes[0, 0],
            clamp_strength=student["previous_cue_strength"],
        )
        self.assertEqual(samples.size, 0)
        decoded, tie, scores = model.decode_slot(terminal[16:32], codes[1])
        teacher = model.teacher_transition(-2, None if decoded == model.UNLABELED else decoded, teacher_noise, freeze)
        with tempfile.TemporaryDirectory(prefix="v4-synthetic-query-replay-") as temporary:
            store = common.AppendOnlyStore(Path(temporary) / "synthetic-store", 16 * 1024 * 1024)
            initial_descriptor = store.put_f64(initial, kind="synthetic-query-initial")
            noise_descriptor = store.put_f64(noise, kind="synthetic-query-noise")
            teacher_descriptor = store.put_f64(teacher_noise, kind="synthetic-teacher-seed")
            artifacts = {
                "teacher_before": store.put_f64(teacher["before"], kind="synthetic-teacher-before"),
                "teacher_after": store.put_f64(teacher["after"], kind="synthetic-teacher-after"),
            }
            row_ids = (
                "0/UNIT_SHARED/SHARED/query_student_initial/0",
                "0/UNIT_SHARED/SHARED/query_student_langevin/0",
                "0/UNIT_SHARED/SHARED/teacher_query_initial/0",
            )
            receipts = {
                row_ids[0]: {"raw_array": initial_descriptor},
                row_ids[1]: {"raw_array": noise_descriptor},
                row_ids[2]: {"raw_array": teacher_descriptor},
            }
            query = {
                "artifacts": artifacts,
                "decoded_label": decoded,
                "tie": tie,
                "scores": scores,
                "teacher_decoded": teacher["decoded"],
            }
            replayed = validate_results._replay_query(
                store.root,
                0,
                "V4_H_FWD",
                0,
                query,
                arm,
                coupling,
                codes,
                initial,
                initial,
                noise,
                noise,
                terminal,
                freeze,
                receipts,
                covariance_derived=False,
            )
            self.assertEqual(replayed["decoded"], decoded)
            corrupted_terminal = terminal.copy()
            corrupted_terminal[0] += 0.25
            with self.assertRaises(common.V4Error):
                validate_results._replay_query(
                    store.root,
                    0,
                    "V4_H_FWD",
                    0,
                    query,
                    arm,
                    coupling,
                    codes,
                    initial,
                    initial,
                    noise,
                    noise,
                    corrupted_terminal,
                    freeze,
                    receipts,
                    covariance_derived=False,
                )

    def test_validator_replays_hebb_write_from_seed_arrays(self) -> None:
        import copy
        import numpy as np

        freeze = common.validate_static_contract(hostile=False)["freeze"]
        arm = next(row for row in freeze["arms"] if row["id"] == "V4_H_FWD")
        student = freeze["operational_dynamics"]["student"]
        codes = model.codebook_from_offsets(
            np.random.Generator(np.random.PCG64(9001)).uniform(0.0, 2.0 * np.pi, 10)
        )
        teacher_noise = np.random.Generator(np.random.PCG64(0)).uniform(0.0, 2.0 * np.pi, 10)
        teacher = model.teacher_transition(-2, -1, teacher_noise, freeze)
        self.assertEqual(teacher["decoded"], -1)
        generator = np.random.Generator(np.random.PCG64(9002))
        initial = generator.uniform(0.0, 2.0 * np.pi, 32)
        noise = generator.standard_normal(student["hebb_relax_steps"] * 32)
        before = np.zeros((32, 32), dtype=np.float64)
        terminal, samples = model.student_langevin(
            initial,
            before,
            noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=codes[0, 0],
            clamp_strength=student["previous_cue_strength"],
            secondary_clamp_indices=slice(16, 32),
            secondary_clamp_code=codes[1, 1],
            secondary_clamp_strength=student["live_hebb_clamp_strength"],
        )
        self.assertEqual(samples.size, 0)
        proposal, delta = model.hebb_update(before, terminal, freeze)
        with tempfile.TemporaryDirectory(prefix="v4-synthetic-hebb-replay-") as temporary:
            store = common.AppendOnlyStore(Path(temporary) / "synthetic-store", 16 * 1024 * 1024)
            teacher_seed = store.put_f64(teacher_noise, kind="synthetic-teacher-seed")
            initial_seed = store.put_f64(initial, kind="synthetic-training-initial")
            noise_seed = store.put_f64(noise, kind="synthetic-hebb-noise")
            seed_draw = model.SeedDraw(
                "synthetic/hebb-noise/0",
                noise,
                noise_seed,
                "0" * 64,
                "1" * 64,
            )
            telemetry, telemetry_blob, canonical_stage = runner._hebb_telemetry(
                store,
                terminal,
                delta,
                initial,
                seed_draw,
            )
            stage = {
                "ordinal": 0,
                "K_before_raw": store.put_f64(before, kind="synthetic-K-before-raw"),
                "K_before_canonical": store.put_f64(before, kind="synthetic-K-before-canonical"),
                "delta_raw": store.put_f64(delta, kind="synthetic-delta-raw"),
                "delta_canonical": store.put_f64(delta, kind="synthetic-delta-canonical"),
                "K_after_raw": store.put_f64(proposal, kind="synthetic-K-after-raw"),
                "K_after_canonical": store.put_f64(proposal, kind="synthetic-K-after-canonical"),
                "teacher_before": store.put_f64(teacher["before"], kind="synthetic-teacher-before"),
                "teacher_after": store.put_f64(teacher["after"], kind="synthetic-teacher-after"),
                "canonical_stage_artifacts": canonical_stage,
                "physical_stage_artifacts": dict(canonical_stage),
                "physical_swap": False,
                "telemetry": telemetry_blob,
            }
            receipts = {
                "0/UNIT_SHARED/SHARED/teacher_training_initial/0": {"raw_array": teacher_seed},
                "0/COVARIANCE_PAIR/PAIR_H_NORMAL_SIMULTANEOUS/training_initial/0": {"raw_array": initial_seed},
                "0/COVARIANCE_PAIR/PAIR_H_NORMAL_SIMULTANEOUS/hebb_langevin/0": {"raw_array": noise_seed},
            }
            event = {
                "decoded_post_release_target": -1,
                "teacher_valid": True,
                "write_applied": True,
            }
            replayed = validate_results._replay_training_step(
                store.root,
                0,
                "V4_H_FWD",
                0,
                event,
                stage,
                arm,
                codes,
                before,
                freeze,
                receipts,
                telemetry,
            )
            self.assertTrue(np.array_equal(replayed, proposal))
            corrupted = copy.deepcopy(stage)
            altered_terminal = terminal.copy()
            altered_terminal[0] += 0.25
            corrupted["canonical_stage_artifacts"]["terminal"] = store.put_f64(
                altered_terminal,
                kind="synthetic-corrupted-terminal",
            )
            with self.assertRaises(common.V4Error):
                validate_results._replay_training_step(
                    store.root,
                    0,
                    "V4_H_FWD",
                    0,
                    event,
                    corrupted,
                    arm,
                    codes,
                    before,
                    freeze,
                    receipts,
                    telemetry,
                )

    def test_validator_replays_centered_ep_write_from_paired_seed_arrays(self) -> None:
        import copy
        import numpy as np

        freeze = common.validate_static_contract(hostile=False)["freeze"]
        arm = next(row for row in freeze["arms"] if row["id"] == "V4_E_FWD")
        student = freeze["operational_dynamics"]["student"]
        ep = freeze["learning"]["centered_ep"]
        codes = model.codebook_from_offsets(
            np.random.Generator(np.random.PCG64(9101)).uniform(0.0, 2.0 * np.pi, 10)
        )
        teacher_noise = np.random.Generator(np.random.PCG64(0)).uniform(0.0, 2.0 * np.pi, 10)
        teacher = model.teacher_transition(-2, -1, teacher_noise, freeze)
        self.assertEqual(teacher["decoded"], -1)
        generator = np.random.Generator(np.random.PCG64(9102))
        initial = generator.uniform(0.0, 2.0 * np.pi, 32)
        phase_draws = student["ep_total_steps_per_phase"] * 32
        free_noise = generator.standard_normal(phase_draws)
        signed_noise = generator.standard_normal(phase_draws)
        before = np.zeros((32, 32), dtype=np.float64)
        free_terminal, free_samples = model.student_langevin(
            initial,
            before,
            free_noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=codes[0, 0],
            clamp_strength=student["previous_cue_strength"],
            burn_in=student["ep_burn_in_steps_per_phase"],
            sample_count=student["ep_samples_per_phase"],
            sample_stride=student["ep_sample_stride_steps"],
        )
        minus_terminal, minus_samples = model.student_langevin(
            free_terminal.copy(),
            before,
            signed_noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=codes[0, 0],
            clamp_strength=student["previous_cue_strength"],
            loss_code=codes[1, 1],
            signed_nudge=ep["nudge"],
            burn_in=student["ep_burn_in_steps_per_phase"],
            sample_count=student["ep_samples_per_phase"],
            sample_stride=student["ep_sample_stride_steps"],
        )
        plus_terminal, plus_samples = model.student_langevin(
            free_terminal.copy(),
            before,
            signed_noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=codes[0, 0],
            clamp_strength=student["previous_cue_strength"],
            loss_code=codes[1, 1],
            signed_nudge=-ep["nudge"],
            burn_in=student["ep_burn_in_steps_per_phase"],
            sample_count=student["ep_samples_per_phase"],
            sample_stride=student["ep_sample_stride_steps"],
        )
        proposal, delta, contrast = model.ep_update(
            before,
            model.unordered_observables(minus_samples),
            model.unordered_observables(plus_samples),
            freeze,
        )
        with tempfile.TemporaryDirectory(prefix="v4-synthetic-ep-replay-") as temporary:
            store = common.AppendOnlyStore(Path(temporary) / "synthetic-store", 32 * 1024 * 1024)
            teacher_seed = store.put_f64(teacher_noise, kind="synthetic-teacher-seed")
            initial_seed = store.put_f64(initial, kind="synthetic-training-initial")
            free_seed = store.put_f64(free_noise, kind="synthetic-free-noise")
            signed_seed = store.put_f64(signed_noise, kind="synthetic-signed-noise")
            free_draw = model.SeedDraw("synthetic/free/0", free_noise, free_seed, "0" * 64, "1" * 64)
            signed_draw = model.SeedDraw("synthetic/signed/0", signed_noise, signed_seed, "0" * 64, "1" * 64)
            telemetry, telemetry_blob, canonical_stage = runner._ep_telemetry(
                store,
                freeze,
                target_code=codes[1, 1],
                free_start=initial,
                free_terminal=free_terminal,
                free_samples=free_samples,
                minus_terminal=minus_terminal,
                minus_samples=minus_samples,
                plus_terminal=plus_terminal,
                plus_samples=plus_samples,
                contrast=contrast,
                delta=delta,
                physical_after=proposal,
                free_noise=free_draw,
                signed_noise=signed_draw,
                clamp_code=codes[0, 0],
                k_before=before,
            )
            stage = {
                "ordinal": 0,
                "K_before_raw": store.put_f64(before, kind="synthetic-K-before-raw"),
                "K_before_canonical": store.put_f64(before, kind="synthetic-K-before-canonical"),
                "delta_raw": store.put_f64(delta, kind="synthetic-delta-raw"),
                "delta_canonical": store.put_f64(delta, kind="synthetic-delta-canonical"),
                "K_after_raw": store.put_f64(proposal, kind="synthetic-K-after-raw"),
                "K_after_canonical": store.put_f64(proposal, kind="synthetic-K-after-canonical"),
                "teacher_before": store.put_f64(teacher["before"], kind="synthetic-teacher-before"),
                "teacher_after": store.put_f64(teacher["after"], kind="synthetic-teacher-after"),
                "canonical_stage_artifacts": canonical_stage,
                "physical_stage_artifacts": dict(canonical_stage),
                "physical_swap": False,
                "telemetry": telemetry_blob,
            }
            receipts = {
                "0/UNIT_SHARED/SHARED/teacher_training_initial/0": {"raw_array": teacher_seed},
                "0/COVARIANCE_PAIR/PAIR_E_NORMAL_SIMULTANEOUS/training_initial/0": {"raw_array": initial_seed},
                "0/COVARIANCE_PAIR/PAIR_E_NORMAL_SIMULTANEOUS/ep_free_langevin/0": {"raw_array": free_seed},
                "0/COVARIANCE_PAIR/PAIR_E_NORMAL_SIMULTANEOUS/ep_signed_langevin/0": {"raw_array": signed_seed},
            }
            event = {
                "decoded_post_release_target": -1,
                "teacher_valid": True,
                "write_applied": True,
            }
            replayed = validate_results._replay_training_step(
                store.root,
                0,
                "V4_E_FWD",
                0,
                event,
                stage,
                arm,
                codes,
                before,
                freeze,
                receipts,
                telemetry,
            )
            self.assertTrue(np.array_equal(replayed, proposal))
            corrupted = copy.deepcopy(stage)
            altered = plus_samples.copy()
            altered[0, 0] += 0.25
            corrupted["canonical_stage_artifacts"]["plus_samples"] = store.put_f64(
                altered,
                kind="synthetic-corrupted-plus-samples",
            )
            with self.assertRaises(common.V4Error):
                validate_results._replay_training_step(
                    store.root,
                    0,
                    "V4_E_FWD",
                    0,
                    event,
                    corrupted,
                    arm,
                    codes,
                    before,
                    freeze,
                    receipts,
                    telemetry,
                )


if __name__ == "__main__":
    unittest.main()
