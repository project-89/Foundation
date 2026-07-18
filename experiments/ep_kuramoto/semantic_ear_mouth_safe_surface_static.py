"""AST-only v1.6 safe-surface checker.

The checker reads exactly two declared files: the pure model source and the
frozen v1.6 fixture.  It never imports or executes the candidate model.
"""

import ast
import hashlib
import json
import pathlib


MODEL_PATH = pathlib.Path("experiments/ep_kuramoto/semantic_ear_mouth_safe_model.py")
FIXTURE_PATH = pathlib.Path("docs/SEMANTIC_EAR_MOUTH_V1_6_SAFE_SURFACE_FIXTURES.json")

EXPECTED_MODEL_BYTES = 32094
EXPECTED_MODEL_SHA256 = "2aa823e2a25e082033f12617768e9980377dc765674bdf3d765a12a6c86be550"
EXPECTED_FIXTURE_BYTES = 21433
EXPECTED_FIXTURE_SHA256 = "b57231093ea06d107bcf616e44df189116a7bdb2ed8dabedcbc6db23530ebe89"

EXPECTED_OVERRIDE_IDS = (
    "M107",
    "M108",
    "M109",
    "M110",
    "M111",
    "M112",
    "M113",
    "M114",
    "M138",
    "M143",
    "M144",
    "M145",
    "M146",
    "M147",
    "M148",
    "M149",
    "M150",
    "M151",
    "M152",
    "M153",
    "M154",
    "M155",
    "M156",
    "M157",
    "M158",
    "M159",
    "M160",
    "M161",
)

EXPECTED_STOP_BOUNDARIES = (
    "before_validation",
    "after_validation_before_acquisition",
    "after_acquisition_before_virtual_mirror",
    "after_virtual_mirror_before_final_comparison",
    "after_final_comparison_before_modeled_authorization",
)

EXPECTED_FROZEN_ARTIFACT_IDENTITIES = (
    (
        "docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md",
        83175,
        "c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109",
        "20260718T130102Z-LM-SEMANTIC-EAR-MOUTH-artifact-c24aa99a806f",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json",
        79520,
        "052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4",
        "20260718T130138Z-LM-SEMANTIC-EAR-MOUTH-artifact-213de5bcff4e",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_AMENDMENT.md",
        12315,
        "5f28061d4908701f3996ed44d150384584b26c1d5c2954a28d29f2b432f0f610",
        "20260718T130213Z-LM-SEMANTIC-EAR-MOUTH-artifact-6fc3f8325947",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_LIFECYCLE_FIXTURES.json",
        4789,
        "8fec0e21321e9cf605add52e4da819843d236d8224fdff005cf6be47bf8335d0",
        "20260718T130249Z-LM-SEMANTIC-EAR-MOUTH-artifact-2a25d9cfcba3",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_R2_AMENDMENT.md",
        16408,
        "57bc52a1be84fb456f3c9ab9bdc49d6ba6361f91981c073005c5260b6060804c",
        "20260718T130326Z-LM-SEMANTIC-EAR-MOUTH-artifact-692e047b0583",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_R2_LAUNCH_FIXTURES.json",
        5451,
        "c4768346b55666f7c764e62043ed0e1c96fd8aac8f2ff3d1a8f04566676424d6",
        "20260718T130402Z-LM-SEMANTIC-EAR-MOUTH-artifact-5c0fdcc294e9",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_R3_AMENDMENT.md",
        27845,
        "a9d8ecb5215ab6c00418f3766013dc47b4be83a6387c27fc0972310592c02895",
        "20260718T130442Z-LM-SEMANTIC-EAR-MOUTH-artifact-dd8c8e9ab425",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_5_R3_REF_CAS_FIXTURES.json",
        7994,
        "c8d4fee062380b0134f6d26547ec36f2f71ebdc2ff7ab4bbe3ec38d21a4329c3",
        "20260718T130520Z-LM-SEMANTIC-EAR-MOUTH-artifact-cf22cff41332",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_6_SAFE_SURFACE_AMENDMENT.md",
        16649,
        "da3a9961d52634d956274660d85aa35c7c1ddad920af2e170ca1a0a1e9d9dc31",
        "20260718T130556Z-LM-SEMANTIC-EAR-MOUTH-artifact-46a2c6236324",
    ),
    (
        "docs/SEMANTIC_EAR_MOUTH_V1_6_SAFE_SURFACE_FIXTURES.json",
        21433,
        "b57231093ea06d107bcf616e44df189116a7bdb2ed8dabedcbc6db23530ebe89",
        "20260718T130631Z-LM-SEMANTIC-EAR-MOUTH-artifact-846533865b25",
    ),
)

EXPECTED_MANIFEST = (
    ("packet", "LM-SEMANTIC-EAR-MOUTH"),
    ("actor", "codex-ear-mouth-builder"),
    ("role", "builder"),
    ("packet_stage", "building"),
    ("safe_surface_status", "frozen"),
    ("model_kind", "pure_in_memory_safe_surface"),
    ("claim_schema", "pure_launch_control_v1_6"),
    ("fixed_identity", "semantic_ear_mouth_v1_6_safe_surface"),
    ("allowed_capabilities", ()),
    ("frozen_candidate_commit", "f2e08db7ed31fcc17f7af5c4b232877f13f95628"),
    ("receipt_introduction_commit", "34614bc4679fc9aa982e6fe30db53b4e0a40d05a"),
    ("referee_report_commit", "693952b666f03f2871ac42f687dc3d2982d1c23c"),
    ("freeze_transition_commit", "63147049167fcbfb31857f485432fbbe2e0b9496"),
    ("frozen_artifact_count", 10),
    ("production_execution_authorized", False),
    ("calibration_authorized", False),
    ("science_authorized", False),
    ("ready_to_fire_authorized", False),
)

REQUIRED_FUNCTIONS = (
    "vacant",
    "consumed",
    "incident",
    "injected_stop",
    "acquire",
    "validation_failure",
    "apply_injected_stop",
    "acquisition_trace",
    "fold_schedule",
    "at_most_one_winner",
    "consumed_is_monotone",
    "incident_is_absorbing",
    "loser_never_adopts",
    "schedule_invariants_hold",
    "dag_valid",
    "unique_introduction_valid",
    "declarative_manifest_valid",
    "safe_transcript_valid",
    "virtual_mirror_valid",
    "preauthorization_valid",
    "budget_gate_without_host_charge_receipt",
    "run_injected_stop_case",
    "evaluate_override",
    "all_override_mutations_killed",
    "excluded_erasure_counterexample_valid",
    "zero_authority_flags_hold",
    "pure_model_self_test",
)

FALSE_AUTHORITY_FLAGS = (
    "PRODUCTION_EXECUTION_AUTHORIZED",
    "CALIBRATION_AUTHORIZED",
    "SCIENCE_AUTHORIZED",
    "READY_TO_FIRE_AUTHORIZED",
    "BUILD_AUTHORIZED",
    "SAFE_MODEL_BUILD_AUTHORIZED_BY_MODEL",
)

ZERO_AUTHORITY_COUNTS = (
    "ACCEPTED_PRODUCTION_LAUNCHES",
    "VERDICT_LAUNCHES_AUTHORIZED",
    "SCIENTIFIC_ATTEMPTS_BEGUN",
    "SCIENTIFIC_ATTEMPTS_COMPLETED",
    "CALIBRATION_OR_RESULT_ARTIFACTS",
    "RAW_STORES",
    "SCIENTIFIC_TOKENS",
    "SCIENTIFIC_STATE_SENTINEL",
    "EXTERNAL_SIDE_EFFECT_COUNT",
)

FORBIDDEN_IDENTIFIERS = (
    "open",
    "exec",
    "eval",
    "compile",
    "input",
    "globals",
    "locals",
    "vars",
    "getattr",
    "setattr",
    "delattr",
    "dir",
    "breakpoint",
    "help",
    "exit",
    "quit",
    "subprocess",
    "os",
    "sys",
    "socket",
    "threading",
    "multiprocessing",
    "signal",
    "time",
    "datetime",
    "random",
    "secrets",
    "uuid",
    "platform",
    "ctypes",
    "cffi",
    "resource",
    "tempfile",
    "shutil",
    "glob",
    "pathlib",
    "builtins",
    "importlib",
    "inspect",
    "gc",
    "fork",
    "spawn",
    "kill",
    "chmod",
    "unlink",
    "remove",
    "rename",
    "replace",
    "mkdir",
    "rmdir",
    "read",
    "write",
    "read_bytes",
    "write_bytes",
    "read_text",
    "write_text",
    "array",
    "ndarray",
    "numpy",
    "scipy",
    "dataset",
    "rng",
    "checkpoint",
    "optimizer",
)

PURE_BUILTIN_CALLS = (
    "len",
)


def fail(code):
    raise ValueError(code)


def require(condition, code):
    if not condition:
        fail(code)


def literal_value(node):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Tuple):
        values = ()
        for element in node.elts:
            values = values + (literal_value(element),)
        return values
    fail("non_literal_assignment")


def assignment_map(tree):
    assignments = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            require(len(node.targets) == 1, "multiple_assignment_targets")
            target = node.targets[0]
            require(isinstance(target, ast.Name), "non_name_assignment_target")
            assignments[target.id] = node.value
    return assignments


def function_name_set(tree):
    names = set()
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            names.add(node.name)
    return names


def validate_top_level(tree):
    for index, node in enumerate(tree.body):
        if isinstance(node, ast.Expr):
            require(index == 0 and isinstance(node.value, ast.Constant), "top_level_expression")
        elif isinstance(node, ast.Assign):
            require(len(node.targets) == 1 and isinstance(node.targets[0], ast.Name), "top_level_assignment")
            if isinstance(node.value, ast.Call):
                require(node.targets[0].id == "PURE_MODEL_SELF_TEST_RESULT", "top_level_call_assignment")
                require(isinstance(node.value.func, ast.Name), "indirect_top_level_call")
                require(node.value.func.id == "pure_model_self_test", "unexpected_top_level_call")
                require(len(node.value.args) == 0 and len(node.value.keywords) == 0, "self_test_call_arguments")
        elif isinstance(node, ast.FunctionDef):
            require(len(node.decorator_list) == 0, "function_decorator")
        elif isinstance(node, ast.Assert):
            require(isinstance(node.test, ast.Name), "top_level_assert_shape")
            require(node.test.id == "PURE_MODEL_SELF_TEST_RESULT", "top_level_assert_target")
        else:
            fail("forbidden_top_level_node")


def validate_ast_capabilities(tree):
    forbidden_nodes = (
        ast.Import,
        ast.ImportFrom,
        ast.Attribute,
        ast.ClassDef,
        ast.AsyncFunctionDef,
        ast.Lambda,
        ast.Await,
        ast.Yield,
        ast.YieldFrom,
        ast.With,
        ast.AsyncWith,
        ast.Try,
        ast.Raise,
        ast.Delete,
        ast.Global,
        ast.Nonlocal,
        ast.NamedExpr,
        ast.List,
        ast.Set,
        ast.Dict,
        ast.ListComp,
        ast.SetComp,
        ast.DictComp,
        ast.GeneratorExp,
    )
    functions = function_name_set(tree)
    for node in ast.walk(tree):
        require(not isinstance(node, forbidden_nodes), "forbidden_ast_capability")
        if isinstance(node, ast.Name):
            require("__" not in node.id, "dunder_identifier")
            require(node.id not in FORBIDDEN_IDENTIFIERS, "forbidden_identifier")
        if isinstance(node, ast.arg):
            require("__" not in node.arg, "dunder_argument")
            require(node.arg not in FORBIDDEN_IDENTIFIERS, "forbidden_argument")
        if isinstance(node, ast.FunctionDef):
            require("__" not in node.name, "dunder_function")
            require(node.name not in FORBIDDEN_IDENTIFIERS, "forbidden_function")
        if isinstance(node, ast.Call):
            require(isinstance(node.func, ast.Name), "indirect_call")
            require(node.func.id in functions or node.func.id in PURE_BUILTIN_CALLS, "unapproved_call")


def assignment_literal(assignments, name):
    require(name in assignments, "missing_assignment_" + name)
    return literal_value(assignments[name])


def validate_fixture(fixture):
    require(fixture["schema_version"] == "semantic-ear-mouth-v1.6-safe-surface-fixtures-1", "fixture_schema")
    require(tuple(fixture["effective_contract"]["override_ids"]) == EXPECTED_OVERRIDE_IDS, "fixture_override_ids")
    fixture_rows = tuple(row["id"] for row in fixture["mutation_overrides"])
    require(fixture_rows == EXPECTED_OVERRIDE_IDS, "fixture_mutation_rows")
    require(tuple(fixture["injected_stop"]["boundaries"]) == EXPECTED_STOP_BOUNDARIES, "fixture_stop_boundaries")
    require(fixture["safe_surface"]["candidate_imports"] == [], "fixture_candidate_imports")
    require(fixture["safe_surface"]["external_side_effects_expected"] == 0, "fixture_side_effects")
    require(fixture["safe_surface"]["candidate_filesystem_access"] is False, "fixture_filesystem")
    require(fixture["safe_surface"]["candidate_network_or_ipc_access"] is False, "fixture_network")
    require(fixture["safe_surface"]["candidate_native_or_ffi_access"] is False, "fixture_native")
    require(fixture["safe_surface"]["dynamic_evaluation_or_import"] is False, "fixture_dynamic")
    require(fixture["scientific_conservation"]["rung_credit"] is False, "fixture_rung_credit")
    accounting = fixture["attempt_accounting"]
    require(accounting["accepted_production_launches"] == 0, "fixture_launch_count")
    require(accounting["production_execution_authorized"] is False, "fixture_production")
    require(accounting["calibration_authorized"] is False, "fixture_calibration")
    require(accounting["science_authorized"] is False, "fixture_science")
    require(accounting["ready_to_fire_authorized"] is False, "fixture_ready")


def validate_model_literals(assignments):
    require(assignment_literal(assignments, "SCHEMA_VERSION") == "semantic-ear-mouth-v1.6-pure-model-1", "model_schema")
    require(assignment_literal(assignments, "PACKET_ID") == "LM-SEMANTIC-EAR-MOUTH", "model_packet")
    require(assignment_literal(assignments, "MODEL_KIND") == "pure_in_memory_safe_surface", "model_kind")
    require(assignment_literal(assignments, "INJECTED_STOP_BOUNDARIES") == EXPECTED_STOP_BOUNDARIES, "model_stop_boundaries")
    require(
        assignment_literal(assignments, "FROZEN_ARTIFACT_IDENTITIES") == EXPECTED_FROZEN_ARTIFACT_IDENTITIES,
        "model_frozen_artifacts",
    )
    require(assignment_literal(assignments, "DECLARATIVE_MANIFEST") == EXPECTED_MANIFEST, "model_manifest")
    override_rows = assignment_literal(assignments, "MUTATION_OVERRIDES")
    require(len(override_rows) == 28, "model_override_count")
    require(tuple(row[0] for row in override_rows) == EXPECTED_OVERRIDE_IDS, "model_override_ids")
    require(len(set(row[0] for row in override_rows)) == 28, "model_override_uniqueness")
    for name in FALSE_AUTHORITY_FLAGS:
        require(assignment_literal(assignments, name) is False, "authority_flag_" + name)
    for name in ZERO_AUTHORITY_COUNTS:
        require(assignment_literal(assignments, name) == 0, "authority_count_" + name)
    erasure = assignment_literal(assignments, "EXCLUDED_ERASURE_EDGE")
    require(("status", "deliberately_invalid_and_excluded") in erasure, "erasure_edge_status")
    require(("consequence", "second_winner_becomes_reachable") in erasure, "erasure_edge_consequence")


def validate_required_definitions(tree):
    functions = function_name_set(tree)
    for name in REQUIRED_FUNCTIONS:
        require(name in functions, "missing_function_" + name)


def run_static_check():
    model_bytes = MODEL_PATH.read_bytes()
    fixture_bytes = FIXTURE_PATH.read_bytes()
    require(len(model_bytes) == EXPECTED_MODEL_BYTES, "model_byte_count")
    require(hashlib.sha256(model_bytes).hexdigest() == EXPECTED_MODEL_SHA256, "model_digest")
    require(len(fixture_bytes) == EXPECTED_FIXTURE_BYTES, "fixture_byte_count")
    require(hashlib.sha256(fixture_bytes).hexdigest() == EXPECTED_FIXTURE_SHA256, "fixture_digest")
    require(b"__" not in model_bytes, "raw_dunder_surface")
    tree = ast.parse(model_bytes, filename=str(MODEL_PATH), mode="exec")
    fixture = json.loads(fixture_bytes)
    validate_top_level(tree)
    validate_ast_capabilities(tree)
    assignments = assignment_map(tree)
    validate_required_definitions(tree)
    validate_model_literals(assignments)
    validate_fixture(fixture)
    return {
        "candidate_executed": False,
        "candidate_imported": False,
        "check": "PASS",
        "fixture_bytes": len(fixture_bytes),
        "fixture_sha256": EXPECTED_FIXTURE_SHA256,
        "model_bytes": len(model_bytes),
        "model_sha256": EXPECTED_MODEL_SHA256,
        "override_count": 28,
        "production_execution_authorized": False,
        "ready_to_fire_authorized": False,
        "science_authorized": False,
    }


STATIC_RESULT = run_static_check()
print(json.dumps(STATIC_RESULT, sort_keys=True, separators=(",", ":")))
