"""Pure adversarial checks for the design-only external-worker boundary."""

from __future__ import annotations

import ast
import copy
import hashlib
from pathlib import Path
import unittest

from experiments.lm_core.command_center import external_worker_boundary as boundary


def h(label: str) -> str:
    return hashlib.sha256(label.encode("utf-8")).hexdigest()


def fixture_contract() -> dict:
    bindings = {field: h(field) for field in boundary.REQUALIFICATION_FIELDS}
    return {
        "schema_version": 1,
        "boundary_id": "lm-external-worker-v1-fixture",
        "deployment_class": "design_only_unprivileged",
        "credit": False,
        "execution_enabled": False,
        "host_mutation_authorized": False,
        "science_authorized": False,
        "authority": {
            "claim_digest": h("claim"),
            "claim_id": "claim-fixture",
            "context_sha256": h("context"),
            "execution_id": "execution-fixture",
            "foundation_commit": h("commit"),
            "foundation_tree": h("tree"),
            "session_id": "session-fixture",
        },
        "worker": {
            "dedicated_nonstaff_principal": True,
            "docker_socket_visible": False,
            "epoch": h("worker-epoch"),
            "groups": ["foundation-worker"],
            "installed": False,
            "login_enabled": False,
            "one_live_job_per_uid_epoch": True,
            "principal_kind": "dedicated_service_uid",
            "uid": 620,
        },
        "custody": {
            "bus_owner": "trusted_court",
            "executor_owner": "trusted_court",
            "git_owner": "trusted_court",
            "repository_owner": "trusted_court",
            "worker_direct_access": False,
        },
        "broker": {
            "fixed_tool_surface": sorted(boundary.EXPECTED_TOOLS),
            "peer_authentication": "darwin_getpeereid",
            "socket_directory_owner": "root",
            "socket_directory_worker_writable": False,
            "transport": "unix_domain_socket",
            "worker_supplies_identity": False,
        },
        "descriptors": {
            "allowed_inherited_fds": [0, 1, 2],
            "ambient_handles": False,
            "close_from": 3,
        },
        "gateway": {
            "direct_dns": False,
            "direct_network": False,
            "generic_connect_proxy": False,
            "real_provider_credentials": "trusted_gateway_only",
            "token_scope": "one_uid_epoch_job",
            "worker_credential": "one_job_dummy_token",
        },
        "runtime": {
            "selected_near_term_backend": "docker_worker_near_term_v1",
            "bindings": bindings,
            "backends": {
                "macos": {
                    "dedicated_nonstaff_uid_required": True,
                    "host_os_build": "24G90",
                    "installed": False,
                    "kind": "macos_seatbelt_exact_host_canary_v1",
                    "pf_deny_default_required": True,
                    "portable_proof": False,
                    "requalify_on_drift": True,
                    "root_owned_launchd_required": True,
                    "sandbox_profile_sha256": h("seatbelt-profile"),
                    "scope": "exact_host_creditless_canary",
                    "seatbelt_deprecated": True,
                },
                "docker": {
                    "docker_socket_mounted": False,
                    "drop_all_capabilities": True,
                    "eci_required": True,
                    "explicit_seccomp_profile": True,
                    "installed": False,
                    "kind": "docker_worker_near_term_v1",
                    "network_policy": "trusted_gateway_only_no_dns",
                    "no_host_binds": True,
                    "non_root": True,
                    "read_only_root": True,
                    "requalify_on_drift": True,
                    "scope": "preferred_near_term_production_candidate",
                    "seccomp_profile_sha256": h("seccomp-profile"),
                },
                "microvm": {
                    "installed": False,
                    "kind": "microvm_future_v1",
                    "production_ready": False,
                    "scope": "future_only",
                },
            },
        },
        "parallax": {
            "accesses_authority_storage": False,
            "can_override_argv": False,
            "grants_credit": False,
            "role": "scheduler_only",
        },
        "canaries": sorted(boundary.REQUIRED_CANARIES),
    }


def base_payloads(contract: dict, *, nonce: str = "nonce-one", token: str = "token-one") -> dict:
    worker = contract["worker"]
    authority = contract["authority"]
    runtime_digest = boundary.digest_json(contract["runtime"]["bindings"])
    token_digest = h(token)
    return {
        "seal": {
            "authority_commit": authority["foundation_commit"],
            "claim_digest": authority["claim_digest"],
            "dummy_token_sha256": token_digest,
            "epoch": worker["epoch"],
            "nonce_sha256": h(nonce),
            "runtime_digest": runtime_digest,
            "uid": worker["uid"],
        },
        "peer": {
            "dummy_token_sha256": token_digest,
            "observed_epoch": worker["epoch"],
            "observed_uid": worker["uid"],
        },
        "live": {
            "dummy_token_sha256": token_digest,
            "inherited_fds": [0, 1, 2],
            "live_authority_commit": authority["foundation_commit"],
            "live_claim_digest": authority["claim_digest"],
            "live_claim_state": "active",
            "live_runtime_digest": runtime_digest,
            "observed_epoch": worker["epoch"],
            "observed_uid": worker["uid"],
        },
    }


def event(sequence: int, job_id: str, kind: str, payload: dict) -> dict:
    return {"sequence": sequence, "job_id": job_id, "kind": kind, "payload": payload}


def successful_revocation_journal(contract: dict, *, job_id: str = "job-one") -> list[dict]:
    payloads = base_payloads(contract)
    broker_call = dict(payloads["live"])
    broker_call["tool"] = "source_read"
    return [
        event(0, job_id, "seal", payloads["seal"]),
        event(1, job_id, "peer_authenticate", payloads["peer"]),
        event(2, job_id, "activate", payloads["live"]),
        event(3, job_id, "broker_call", broker_call),
        event(4, job_id, "revoke", {"reason": "operator-stop", "worker_acknowledged": False}),
        event(5, job_id, "cleanup", {
            "descriptors_remaining": 0,
            "dummy_token_revoked": True,
            "processes_remaining": 0,
            "socket_unlinked": True,
        }),
    ]


class ContractTests(unittest.TestCase):
    def test_valid_contract_is_deterministic_and_creditless(self) -> None:
        contract = fixture_contract()
        first = boundary.validate_contract(contract)
        second = boundary.validate_contract(copy.deepcopy(contract))
        self.assertEqual(first, second)
        self.assertEqual(boundary.contract_digest(first), boundary.contract_digest(second))
        self.assertFalse(first["credit"])
        self.assertFalse(first["execution_enabled"])
        self.assertFalse(first["science_authorized"])
        self.assertFalse(boundary.HOST_MUTATION_ENABLED)

    def test_unknown_key_and_authority_ceiling_fail(self) -> None:
        for path, value, pattern in (
            (("extra",), True, "keys drifted"),
            (("credit",), True, "exactly False"),
            (("execution_enabled",), True, "exactly False"),
            (("host_mutation_authorized",), True, "exactly False"),
            (("science_authorized",), True, "exactly False"),
        ):
            candidate = fixture_contract()
            candidate[path[0]] = value
            with self.subTest(path=path), self.assertRaisesRegex(
                boundary.BoundaryContractError, pattern
            ):
                boundary.validate_contract(candidate)

    def test_worker_principal_must_be_nonstaff_nonlogin_and_uninstalled(self) -> None:
        mutations = (
            ("groups", ["foundation-worker", "staff"]),
            ("login_enabled", True),
            ("installed", True),
            ("docker_socket_visible", True),
            ("one_live_job_per_uid_epoch", False),
        )
        for field, value in mutations:
            candidate = fixture_contract()
            candidate["worker"][field] = value
            with self.subTest(field=field), self.assertRaises(boundary.BoundaryContractError):
                boundary.validate_contract(candidate)

    def test_court_custody_and_kernel_peer_auth_are_load_bearing(self) -> None:
        mutations = (
            (("custody", "worker_direct_access"), True),
            (("custody", "bus_owner"), "worker"),
            (("broker", "peer_authentication"), "shared_secret_only"),
            (("broker", "socket_directory_worker_writable"), True),
            (("broker", "worker_supplies_identity"), True),
            (("broker", "transport"), "tcp"),
        )
        for (section, field), value in mutations:
            candidate = fixture_contract()
            candidate[section][field] = value
            with self.subTest(field=field), self.assertRaises(boundary.BoundaryContractError):
                boundary.validate_contract(candidate)

    def test_real_credentials_network_and_generic_proxy_are_unrepresentable(self) -> None:
        mutations = (
            ("real_provider_credentials", "worker_environment"),
            ("worker_credential", "provider_api_key"),
            ("token_scope", "reusable"),
            ("direct_dns", True),
            ("direct_network", True),
            ("generic_connect_proxy", True),
        )
        for field, value in mutations:
            candidate = fixture_contract()
            candidate["gateway"][field] = value
            with self.subTest(field=field), self.assertRaises(boundary.BoundaryContractError):
                boundary.validate_contract(candidate)

    def test_descriptor_closure_is_exact(self) -> None:
        for field, value in (
            ("allowed_inherited_fds", [0, 1, 2, 3]),
            ("ambient_handles", True),
            ("close_from", 4),
        ):
            candidate = fixture_contract()
            candidate["descriptors"][field] = value
            with self.subTest(field=field), self.assertRaises(boundary.BoundaryContractError):
                boundary.validate_contract(candidate)

    def test_macos_backend_is_deprecated_exact_host_canary_only(self) -> None:
        for field, value in (
            ("scope", "portable_production"),
            ("seatbelt_deprecated", False),
            ("portable_proof", True),
            ("requalify_on_drift", False),
            ("root_owned_launchd_required", False),
            ("pf_deny_default_required", False),
        ):
            candidate = fixture_contract()
            candidate["runtime"]["backends"]["macos"][field] = value
            with self.subTest(field=field), self.assertRaises(boundary.BoundaryContractError):
                boundary.validate_contract(candidate)

    def test_docker_backend_requires_eci_explicit_seccomp_and_no_host_surface(self) -> None:
        for field, value in (
            ("eci_required", False),
            ("explicit_seccomp_profile", False),
            ("seccomp_profile_sha256", "unconfined"),
            ("docker_socket_mounted", True),
            ("no_host_binds", False),
            ("read_only_root", False),
            ("drop_all_capabilities", False),
            ("network_policy", "default_bridge"),
        ):
            candidate = fixture_contract()
            candidate["runtime"]["backends"]["docker"][field] = value
            with self.subTest(field=field), self.assertRaises(boundary.BoundaryContractError):
                boundary.validate_contract(candidate)

    def test_microvm_remains_future_and_parallax_remains_scheduler(self) -> None:
        mutations = (
            (("runtime", "backends", "microvm", "production_ready"), True),
            (("runtime", "selected_near_term_backend"), "microvm_future_v1"),
            (("parallax", "role"), "authority"),
            (("parallax", "accesses_authority_storage"), True),
            (("parallax", "can_override_argv"), True),
            (("parallax", "grants_credit"), True),
        )
        for path, value in mutations:
            candidate = fixture_contract()
            target = candidate
            for part in path[:-1]:
                target = target[part]
            target[path[-1]] = value
            with self.subTest(path=path), self.assertRaises(boundary.BoundaryContractError):
                boundary.validate_contract(candidate)

    def test_runtime_drift_and_canary_omission_fail(self) -> None:
        candidate = fixture_contract()
        candidate["runtime"]["bindings"]["host_os_build_sha256"] = "24G90"
        with self.assertRaisesRegex(boundary.BoundaryContractError, "SHA-256"):
            boundary.validate_contract(candidate)
        candidate = fixture_contract()
        candidate["canaries"].remove("stale_claim")
        with self.assertRaisesRegex(boundary.BoundaryContractError, "matrix"):
            boundary.validate_contract(candidate)

    def test_module_contains_no_host_mutation_surface(self) -> None:
        path = Path(boundary.__file__)
        tree = ast.parse(path.read_text(encoding="utf-8"))
        imported: set[str] = set()
        calls: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
            elif isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    calls.add(node.func.id)
                elif isinstance(node.func, ast.Attribute):
                    calls.add(node.func.attr)
        self.assertTrue(imported.isdisjoint({
            "ctypes", "grp", "os", "pathlib", "pwd", "shutil", "socket", "subprocess"
        }))
        self.assertTrue(calls.isdisjoint({
            "chmod", "chown", "exec", "fork", "open", "remove", "rename", "run", "system"
        }))


class JournalTests(unittest.TestCase):
    def test_successful_revocation_is_quiescent_and_creditless(self) -> None:
        contract = fixture_contract()
        result = boundary.replay_journal(contract, successful_revocation_journal(contract))
        self.assertEqual(result["jobs"], {"job-one": "cleaned"})
        self.assertTrue(result["quiescent"])
        self.assertFalse(result["credit"])
        self.assertFalse(result["execution_authorized"])
        self.assertFalse(result["science_authorized"])

    def test_wrong_peer_epoch_or_dummy_token_fails(self) -> None:
        for field, value in (
            ("observed_uid", 621),
            ("observed_epoch", h("other-epoch")),
            ("dummy_token_sha256", h("other-token")),
        ):
            contract = fixture_contract()
            journal = successful_revocation_journal(contract)
            journal[1]["payload"][field] = value
            with self.subTest(field=field), self.assertRaises(boundary.BoundaryContractError):
                boundary.replay_journal(contract, journal)

    def test_stale_claim_authority_and_runtime_drift_fail_each_call(self) -> None:
        for field, value in (
            ("live_claim_state", "expired"),
            ("live_claim_digest", h("stale-claim")),
            ("live_authority_commit", h("stale-head")),
            ("live_runtime_digest", h("drifted-runtime")),
            ("observed_uid", 621),
            ("observed_epoch", h("reused-epoch")),
            ("dummy_token_sha256", h("cross-worker-token")),
        ):
            for index in (2, 3):
                contract = fixture_contract()
                journal = successful_revocation_journal(contract)
                journal[index]["payload"][field] = value
                with self.subTest(field=field, index=index), self.assertRaises(
                    boundary.BoundaryContractError
                ):
                    boundary.replay_journal(contract, journal)

    def test_activation_rejects_inherited_descriptor(self) -> None:
        contract = fixture_contract()
        journal = successful_revocation_journal(contract)
        journal[2]["payload"]["inherited_fds"] = [0, 1, 2, 9]
        with self.assertRaisesRegex(boundary.BoundaryContractError, "inherited_fds"):
            boundary.replay_journal(contract, journal)

    def test_unknown_tool_and_noncontiguous_sequence_fail(self) -> None:
        contract = fixture_contract()
        journal = successful_revocation_journal(contract)
        journal[3]["payload"]["tool"] = "shell_exec"
        with self.assertRaisesRegex(boundary.BoundaryContractError, "tool surface"):
            boundary.replay_journal(contract, journal)
        journal = successful_revocation_journal(contract)
        journal[3]["sequence"] = 9
        with self.assertRaisesRegex(boundary.BoundaryContractError, "contiguous"):
            boundary.replay_journal(contract, journal)

    def test_nonce_and_dummy_token_are_single_use(self) -> None:
        for reused in ("nonce", "token"):
            contract = fixture_contract()
            first = successful_revocation_journal(contract)
            payloads = base_payloads(
                contract,
                nonce="nonce-one" if reused == "nonce" else "nonce-two",
                token="token-one" if reused == "token" else "token-two",
            )
            second_seal = event(6, "job-two", "seal", payloads["seal"])
            with self.subTest(reused=reused), self.assertRaisesRegex(
                boundary.BoundaryContractError, "replayed|reused"
            ):
                boundary.replay_journal(contract, [*first, second_seal], require_quiescent=False)

    def test_one_live_job_per_uid_epoch_is_enforced(self) -> None:
        contract = fixture_contract()
        first = base_payloads(contract, nonce="nonce-one", token="token-one")
        second = base_payloads(contract, nonce="nonce-two", token="token-two")
        journal = [
            event(0, "job-one", "seal", first["seal"]),
            event(1, "job-two", "seal", second["seal"]),
        ]
        with self.assertRaisesRegex(boundary.BoundaryContractError, "already own"):
            boundary.replay_journal(contract, journal, require_quiescent=False)

    def test_revoked_worker_cannot_call_or_resume(self) -> None:
        contract = fixture_contract()
        payloads = base_payloads(contract)
        journal = [
            event(0, "job-one", "seal", payloads["seal"]),
            event(1, "job-one", "peer_authenticate", payloads["peer"]),
            event(2, "job-one", "activate", payloads["live"]),
            event(3, "job-one", "revoke", {"reason": "operator-stop", "worker_acknowledged": False}),
            event(4, "job-one", "broker_call", {**payloads["live"], "tool": "source_read"}),
        ]
        with self.assertRaisesRegex(boundary.BoundaryContractError, "state"):
            boundary.replay_journal(contract, journal, require_quiescent=False)

    def test_crash_requires_total_cleanup_and_never_auto_restarts(self) -> None:
        contract = fixture_contract()
        payloads = base_payloads(contract)
        prefix = [
            event(0, "job-one", "seal", payloads["seal"]),
            event(1, "job-one", "peer_authenticate", payloads["peer"]),
            event(2, "job-one", "activate", payloads["live"]),
        ]
        crashed = [
            *prefix,
            event(3, "job-one", "crash", {"automatic_restart": False, "exit_observed": True}),
        ]
        pending = boundary.replay_journal(contract, crashed, require_quiescent=False)
        self.assertEqual(pending["pending_job_ids"], ["job-one"])
        with self.assertRaisesRegex(boundary.BoundaryContractError, "live or unclean"):
            boundary.replay_journal(contract, crashed)
        bad_restart = copy.deepcopy(crashed)
        bad_restart[3]["payload"]["automatic_restart"] = True
        with self.assertRaises(boundary.BoundaryContractError):
            boundary.replay_journal(contract, bad_restart, require_quiescent=False)
        resume = [*crashed, event(4, "job-one", "activate", payloads["live"])]
        with self.assertRaisesRegex(boundary.BoundaryContractError, "state"):
            boundary.replay_journal(contract, resume, require_quiescent=False)

    def test_crash_cleanup_must_close_processes_descriptors_socket_and_token(self) -> None:
        contract = fixture_contract()
        payloads = base_payloads(contract)
        cleanup = {
            "descriptors_remaining": 0,
            "dummy_token_revoked": True,
            "processes_remaining": 0,
            "socket_unlinked": True,
        }
        base = [
            event(0, "job-one", "seal", payloads["seal"]),
            event(1, "job-one", "peer_authenticate", payloads["peer"]),
            event(2, "job-one", "activate", payloads["live"]),
            event(3, "job-one", "crash", {"automatic_restart": False, "exit_observed": True}),
        ]
        for field, value in (
            ("descriptors_remaining", 1),
            ("dummy_token_revoked", False),
            ("processes_remaining", 1),
            ("socket_unlinked", False),
        ):
            candidate = dict(cleanup)
            candidate[field] = value
            with self.subTest(field=field), self.assertRaises(boundary.BoundaryContractError):
                boundary.replay_journal(
                    contract, [*base, event(4, "job-one", "cleanup", candidate)]
                )
        result = boundary.replay_journal(
            contract, [*base, event(4, "job-one", "cleanup", cleanup)]
        )
        self.assertTrue(result["quiescent"])


if __name__ == "__main__":
    unittest.main()
