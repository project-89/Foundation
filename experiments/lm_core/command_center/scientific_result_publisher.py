"""Fail-closed promotion of one completed scientific execution into a v2 RunReceipt.

The executor owns dynamics.  This module owns only the boundary after dynamics:
it validates an already sealed corpus, commits that exact corpus and its custody
evidence, and appends the existing ``run_receipt`` authority object.  It never
interprets a scientific terminal status and every record it emits remains
``credit: false`` until an independent result Review and Decision exist.
"""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
import datetime as dt
import fcntl
import hashlib
import importlib
import importlib.util
import json
import math
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import threading
import types
from typing import Any, Callable, Iterable, Iterator, Mapping, Sequence

from experiments.lm_core.command_center import research_executor, work_objects


class PublicationError(RuntimeError):
    """A scientific result cannot safely cross the authority boundary."""


EP_V4_PROTOCOL_ID = (
    "TWO_SLOT_DELAY_COVARIANCE_V4_FREEZE_53A4F73C_"
    "PREREG_DBD1FD54_MANIFEST_28824_B824FF56"
)
EP_V4_OUTPUT_ROOT = "experiments/lm_core/results/two_slot_delay_covariance_v4"
EP_V4_LEASE_ROOT = "experiments/lm_core/execution_leases/two_slot_delay_covariance_v4"
NURSERY_EP_PROTOCOL_ID = "NURSERY_EP_ASSOCIATIVE_COMMIT_V1_GOVERNED"
NURSERY_EP_OUTPUT = "experiments/lm_core/results/nursery_ep_associative_commit_v1/governed-v1"
NURSERY_EP_CLAIM = "experiments/lm_core/execution_leases/nursery_ep_associative_commit_v1/governed-v1.json"
NURSERY_MULTIWELL_APPEND_RECALL_PROTOCOL_ID = (
    "NURSERY_MULTIWELL_APPEND_RECALL_V1_GOVERNED"
)
NURSERY_MULTIWELL_APPEND_RECALL_EXPERIMENT_ID = (
    "NURSERY_MULTIWELL_APPEND_RECALL_V1"
)
NURSERY_MULTIWELL_APPEND_RECALL_PREREG = (
    "experiments/lm_core/nursery_multiwell_append_recall_v1/"
    "scientific_preregistration.json"
)
NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT = (
    "experiments/lm_core/results/nursery_multiwell_append_recall_v1/governed-v1"
)
NURSERY_MULTIWELL_APPEND_RECALL_CLAIM = (
    "experiments/lm_core/execution_leases/nursery_multiwell_append_recall_v1/"
    "governed-v1.json"
)
NURSERY_MULTIWELL_APPEND_RECALL_MAX_FILES = 4
NURSERY_MULTIWELL_APPEND_RECALL_MAX_BYTES = 5_000_000
NURSERY_MULTIWELL_APPEND_RECALL_POSITIVE = (
    "SUPPORTED_FIVE_MODE_MULTIWELL_APPEND_RECALL"
)
NURSERY_MULTIWELL_APPEND_RECALL_TOKENS = (
    "MULTIWELL_NONERASURE_FAILURE",
    "STATIONARY_WITHOUT_TRANSVERSE_MARGIN",
    "SUPPORTED_TRANSVERSE_MODES_NO_DIRECT_RETURN",
    "SUPPORTED_LOCAL_FIVE_MODE_CARRIER_NO_SOURCE_CAPTURE",
    "SUPPORTED_SOURCE_CAPTURE_NO_CUE_WITHDRAWAL",
    "SUPPORTED_CUE_RECALL_NOT_APPEND_RETAINED",
    "SUPPORTED_FIVE_MODE_APPEND_RECALL_UNSPECIFIC",
    NURSERY_MULTIWELL_APPEND_RECALL_POSITIVE,
)
NURSERY_MULTIWELL_EXECUTABLE_PYTHON_PATHS = (
    "experiments/lm_core/__init__.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v1/__init__.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v1/model.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v1/runner.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v1/validate_results.py",
)
NURSERY_MULTIWELL_V2_PROTOCOL_ID = "NURSERY_MULTIWELL_APPEND_RECALL_V2_GOVERNED"
NURSERY_MULTIWELL_V2_EXPERIMENT_ID = "NURSERY_MULTIWELL_APPEND_RECALL_V2"
NURSERY_MULTIWELL_V2_COMMAND_ID = (
    "RUN_NURSERY_MULTIWELL_APPEND_RECALL_V2_SCIENTIFIC"
)
NURSERY_MULTIWELL_V2_PREREG = (
    "experiments/lm_core/nursery_multiwell_append_recall_v2/"
    "scientific_preregistration.json"
)
NURSERY_MULTIWELL_V2_OUTPUT = (
    "experiments/lm_core/results/nursery_multiwell_append_recall_v2/governed-v2"
)
NURSERY_MULTIWELL_V2_CLAIM = (
    "experiments/lm_core/execution_leases/nursery_multiwell_append_recall_v2/"
    "governed-v2.json"
)
NURSERY_MULTIWELL_V2_MAX_FILES = 4
NURSERY_MULTIWELL_V2_MAX_BYTES = 5_000_000
NURSERY_MULTIWELL_V2_POSITIVE = "SUPPORTED_FIVE_MODE_MULTIWELL_APPEND_RECALL"
NURSERY_MULTIWELL_V2_TOKENS = (
    "MULTIWELL_BOTH_HARD_CONTROLS_FAILED",
    "MULTIWELL_OVERWRITE_CONTROL_FAILED",
    "MULTIWELL_SCRAMBLE_CONTROL_FAILED",
    "MULTIWELL_NONERASURE_FAILURE",
    "STATIONARY_WITHOUT_TRANSVERSE_MARGIN",
    "SUPPORTED_TRANSVERSE_MODES_NO_DIRECT_RETURN",
    "SUPPORTED_LOCAL_FIVE_MODE_CARRIER_NO_SOURCE_CAPTURE",
    "SUPPORTED_SOURCE_CAPTURE_NO_CUE_WITHDRAWAL",
    "SUPPORTED_CUE_RECALL_NOT_APPEND_RETAINED",
    "SUPPORTED_FIVE_MODE_APPEND_RECALL_UNSPECIFIC",
    NURSERY_MULTIWELL_V2_POSITIVE,
)
NURSERY_MULTIWELL_V2_EXECUTABLE_PYTHON_PATHS = (
    "experiments/lm_core/__init__.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/__init__.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/model.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/runner.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/validate_results.py",
)
NURSERY_MULTIWELL_V2_PYTHON_VERSION = (3, 12, 11)
NURSERY_MULTIWELL_V2_PYTHON_SHA256 = (
    "7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2"
)
NURSERY_MULTIWELL_V2_NUMPY_VERSION = "2.2.6"
_AUTHENTICATED_NURSERY_MULTIWELL_V2_NUMPY: Any | None = None
NURSERY_CUE_ASSOCIATION_PROTOCOL_ID = (
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_GOVERNED"
)
NURSERY_CUE_ASSOCIATION_EXPERIMENT_ID = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1"
NURSERY_CUE_ASSOCIATION_COMMAND_ID = (
    "RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_SCIENTIFIC"
)
NURSERY_CUE_ASSOCIATION_PREREG = (
    "experiments/lm_core/nursery_cue_association_frontier_v1/"
    "scientific_preregistration.json"
)
NURSERY_CUE_ASSOCIATION_OUTPUT = (
    "experiments/lm_core/results/nursery_cue_association_frontier_v1/governed-v1"
)
NURSERY_CUE_ASSOCIATION_CLAIM = (
    "experiments/lm_core/execution_leases/nursery_cue_association_frontier_v1/"
    "governed-v1.json"
)
NURSERY_CUE_ASSOCIATION_MAX_FILES = 4
NURSERY_CUE_ASSOCIATION_MAX_BYTES = 5_000_000
NURSERY_CUE_ASSOCIATION_TOKENS = (
    "CUE_ASSOCIATION_DIRECT_BASIN_CONTROL_FAILED",
    "CUE_ASSOCIATION_ORACLE_NO_ENTRY",
    "CUE_ASSOCIATION_ORACLE_NO_RELEASE_RETENTION",
    "CUE_ASSOCIATION_WRONG_CUE_SPECIFICITY_FAILED",
    "CUE_ASSOCIATION_FRONTIER_NONMONOTONE_PATTERN",
    "SUPPORTED_ORACLE_ENTRY_NO_LEARNED_CUE_ENTRY",
    "LEARNED_CUE_ENTRY_NO_AUTONOMOUS_RETENTION",
    "SUPPORTED_LEARNED_CUE_ASSOCIATION_FRONTIER_P2",
    "SUPPORTED_LEARNED_CUE_ASSOCIATION_FRONTIER_P3",
    "SUPPORTED_LEARNED_CUE_ASSOCIATION_FRONTIER_P4",
    "SUPPORTED_LEARNED_CUE_ASSOCIATION_THROUGH_P5",
)
NURSERY_CUE_ASSOCIATION_EXECUTABLE_PYTHON_PATHS = (
    "experiments/lm_core/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/model.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/runner.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/validate_results.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/__init__.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/model.py",
)
NURSERY_CUE_ASSOCIATION_V2_RESULT_DEPENDENCY = {
    "decision_sha256": (
        "ef3c72ff7203bb33c0c1da9445c32099341b7e48995a04d28e54fa63457680ec"
    ),
    "work_id": "lmw2-0f845171e9ed11b4153ac7a9d373ae79",
    "work_spec_sha256": (
        "6b31892898e002be8820fead64c749355d05de558a280657e69a662a8a52c02c"
    ),
}
NURSERY_CUE_ASSOCIATION_PUBLISHER_SOURCE_DEPENDENCY = {
    "decision_sha256": (
        "33db6f6ae606f7b4d4d04a3c49baaf90fcd93d2845b1b85bbd0f9716c1ebf5bc"
    ),
    "work_id": "lmw2-d9bce706b000f2281ea274239b13cb28",
    "work_spec_sha256": (
        "f88813df3af7e26f83820b315f935e6dac21ba8481ad46198ed6a6b9e5827b24"
    ),
}
NURSERY_CUE_ASSOCIATION_PUBLISHER_ACTIVATION_DEPENDENCY = {
    "decision_sha256": (
        "5ef6a3064b034bd6a81d288eed22221fd6607ba8a754dfe53c99cfa1852edc96"
    ),
    "work_id": "lmw2-563867e5eda4d9649ad7fa6c14de7709",
    "work_spec_sha256": (
        "6ddc466eb0e24a28df8fdd63adf859044b24d819350d4367b2631272cd776081"
    ),
}
NURSERY_CUE_ASSOCIATION_PACKAGE = (
    "experiments.lm_core.nursery_cue_association_frontier_v1"
)
NURSERY_CUE_ASSOCIATION_BASE_PACKAGE: str | None = None
NURSERY_CUE_ASSOCIATION_BASE_MODEL_ATTRIBUTE = "v1"
NURSERY_CUE_ASSOCIATION_PREREG_STATUS = "source-donor-frozen"
NURSERY_CUE_ASSOCIATION_RUNNER = (
    "experiments/lm_core/nursery_cue_association_frontier_v1/runner.py"
)
NURSERY_CUE_ASSOCIATION_VALIDATOR = (
    "experiments/lm_core/nursery_cue_association_frontier_v1/validate_results.py"
)
NURSERY_CUE_ASSOCIATION_CLAIM_ID = (
    "nursery-cue-association-frontier-v1-scientific-execution"
)
NURSERY_CUE_ASSOCIATION_PREREG_SCHEMA = (
    "nursery-cue-association-frontier-v1-scientific-preregistration-v1"
)
NURSERY_CUE_ASSOCIATION_CLAIM_SCHEMA = (
    "nursery-cue-association-frontier-v1-execution-claim-v1"
)
NURSERY_CUE_ASSOCIATION_RESULT_SCHEMA = (
    "nursery-cue-association-frontier-v1-result-v1"
)
NURSERY_CUE_ASSOCIATION_COMPLETE_SCHEMA = (
    "nursery-cue-association-frontier-v1-complete-v1"
)
NURSERY_CUE_ASSOCIATION_REQUIRED_DEPENDENCIES = (
    NURSERY_CUE_ASSOCIATION_V2_RESULT_DEPENDENCY,
    NURSERY_CUE_ASSOCIATION_PUBLISHER_SOURCE_DEPENDENCY,
    NURSERY_CUE_ASSOCIATION_PUBLISHER_ACTIVATION_DEPENDENCY,
)

NURSERY_CUE_ASSOCIATION_V1_1_PROTOCOL_ID = (
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_GOVERNED"
)
NURSERY_CUE_ASSOCIATION_V1_1_EXPERIMENT_ID = (
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1"
)
NURSERY_CUE_ASSOCIATION_V1_1_COMMAND_ID = (
    "RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_SCIENTIFIC"
)
NURSERY_CUE_ASSOCIATION_V1_1_PREREG = (
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/"
    "scientific_preregistration.json"
)
NURSERY_CUE_ASSOCIATION_V1_1_OUTPUT = (
    "experiments/lm_core/results/nursery_cue_association_frontier_v1_1/"
    "governed-v1-1"
)
NURSERY_CUE_ASSOCIATION_V1_1_CLAIM = (
    "experiments/lm_core/execution_leases/"
    "nursery_cue_association_frontier_v1_1/governed-v1-1.json"
)
NURSERY_CUE_ASSOCIATION_V1_1_PACKAGE = (
    "experiments.lm_core.nursery_cue_association_frontier_v1_1"
)
NURSERY_CUE_ASSOCIATION_V1_1_RUNNER = (
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/runner.py"
)
NURSERY_CUE_ASSOCIATION_V1_1_VALIDATOR = (
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/"
    "validate_results.py"
)
NURSERY_CUE_ASSOCIATION_V1_1_EXECUTABLE_PYTHON_PATHS = (
    "experiments/lm_core/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/model.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/runner.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/validate_results.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/model.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/runner.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/validate_results.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/__init__.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/model.py",
)
NURSERY_CUE_ASSOCIATION_V1_2_PROTOCOL_ID = (
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_GOVERNED"
)
NURSERY_CUE_ASSOCIATION_V1_2_EXPERIMENT_ID = (
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2"
)
NURSERY_CUE_ASSOCIATION_V1_2_COMMAND_ID = (
    "RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_SCIENTIFIC"
)
NURSERY_CUE_ASSOCIATION_V1_2_PREREG = (
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/"
    "scientific_preregistration.json"
)
NURSERY_CUE_ASSOCIATION_V1_2_OUTPUT = (
    "experiments/lm_core/results/nursery_cue_association_frontier_v1_2/"
    "governed-v1-2"
)
NURSERY_CUE_ASSOCIATION_V1_2_CLAIM = (
    "experiments/lm_core/execution_leases/"
    "nursery_cue_association_frontier_v1_2/governed-v1-2.json"
)
NURSERY_CUE_ASSOCIATION_V1_2_PACKAGE = (
    "experiments.lm_core.nursery_cue_association_frontier_v1_2"
)
NURSERY_CUE_ASSOCIATION_V1_2_RUNNER = (
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/runner.py"
)
NURSERY_CUE_ASSOCIATION_V1_2_VALIDATOR = (
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/"
    "validate_results.py"
)
NURSERY_CUE_ASSOCIATION_V1_2_EXECUTABLE_PYTHON_PATHS = (
    "experiments/lm_core/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/model.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/runner.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/validate_results.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/model.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/runner.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/validate_results.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/model.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/runner.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/validate_results.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/__init__.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/model.py",
)
NURSERY_CUE_ASSOCIATION_V1_SOURCE_ACTIVATION_DEPENDENCY = {
    "decision_sha256": (
        "5012743593da55d04d0696c4c116c3d56c09b68378ae17a29886278df749691a"
    ),
    "work_id": "lmw2-de56eb0b2fbddc3ed7306de60422f8aa",
    "work_spec_sha256": (
        "f9723f4634f722e24ccfb2aecf4ed5a69e9cc4f4e55e3781e30fae523d710abe"
    ),
}
NURSERY_CUE_ASSOCIATION_P2_RULE_DEPENDENCY = {
    "decision_sha256": (
        "5429c923e505bb49d20a08bc2c1a3b4cad94dca49afc99083127d02bbadaa464"
    ),
    "work_id": "lmw2-3d02b7649019dfd1213d951c8cdad5c0",
    "work_spec_sha256": (
        "4d080fc4b2f01e5ec4d7eb351d18f4275c1d3809955424facb4ab388849670f6"
    ),
}
NURSERY_CUE_ASSOCIATION_CRM_ACTIVATION_DEPENDENCY = {
    "decision_sha256": (
        "1da50142d517bf22f4663a09f7885d2b87d77a8127aeb61a5344f092f16485c4"
    ),
    "work_id": "lmw2-dfa073d341ce8a21b8296fd6b404bb64",
    "work_spec_sha256": (
        "4558ee0eb84721d4a217dcdd93651df789bec8b5e740b794dd05a81ac78e7d1a"
    ),
}
NURSERY_CUE_ASSOCIATION_V1_1_REQUIRED_DEPENDENCIES = (
    NURSERY_CUE_ASSOCIATION_V2_RESULT_DEPENDENCY,
    NURSERY_CUE_ASSOCIATION_PUBLISHER_SOURCE_DEPENDENCY,
    NURSERY_CUE_ASSOCIATION_PUBLISHER_ACTIVATION_DEPENDENCY,
    NURSERY_CUE_ASSOCIATION_V1_SOURCE_ACTIVATION_DEPENDENCY,
    NURSERY_CUE_ASSOCIATION_P2_RULE_DEPENDENCY,
    NURSERY_CUE_ASSOCIATION_CRM_ACTIVATION_DEPENDENCY,
)
NURSERY_CUE_ASSOCIATION_E20_ACTIVATION_DEPENDENCY = {
    "decision_sha256": (
        "a20ea81d718fdfbe8270fcb013f636a5d70b2c87ff2cbf8efddeb6e14f4e52b5"
    ),
    "work_id": "lmw2-5c60bc398454c1ac2232f33cf57fdb30",
    "work_spec_sha256": (
        "201648f3d3f63fb8ff1155b8310e003f1e454ff8d4bb806756d129cead541c6f"
    ),
}
NURSERY_CUE_ASSOCIATION_V1_2_REQUIRED_DEPENDENCIES = (
    *NURSERY_CUE_ASSOCIATION_V1_1_REQUIRED_DEPENDENCIES,
    NURSERY_CUE_ASSOCIATION_E20_ACTIVATION_DEPENDENCY,
)


@dataclass(frozen=True)
class _CueAssociationPublisherBinding:
    protocol_id: str
    experiment_id: str
    command_id: str
    prereg: str
    output: str
    claim: str
    package: str
    base_package: str | None
    runner: str
    validator: str
    executable_python_paths: tuple[str, ...]
    claim_id: str
    prereg_schema: str
    claim_schema: str
    result_schema: str
    complete_schema: str
    required_dependencies: tuple[Mapping[str, str], ...]
    base_model_attribute: str = "v1"
    prereg_status: str = "source-donor-frozen"


NURSERY_CUE_ASSOCIATION_V1_BINDING = _CueAssociationPublisherBinding(
    protocol_id=NURSERY_CUE_ASSOCIATION_PROTOCOL_ID,
    experiment_id=NURSERY_CUE_ASSOCIATION_EXPERIMENT_ID,
    command_id=NURSERY_CUE_ASSOCIATION_COMMAND_ID,
    prereg=NURSERY_CUE_ASSOCIATION_PREREG,
    output=NURSERY_CUE_ASSOCIATION_OUTPUT,
    claim=NURSERY_CUE_ASSOCIATION_CLAIM,
    package=NURSERY_CUE_ASSOCIATION_PACKAGE,
    base_package=NURSERY_CUE_ASSOCIATION_BASE_PACKAGE,
    runner=NURSERY_CUE_ASSOCIATION_RUNNER,
    validator=NURSERY_CUE_ASSOCIATION_VALIDATOR,
    executable_python_paths=NURSERY_CUE_ASSOCIATION_EXECUTABLE_PYTHON_PATHS,
    claim_id=NURSERY_CUE_ASSOCIATION_CLAIM_ID,
    prereg_schema=NURSERY_CUE_ASSOCIATION_PREREG_SCHEMA,
    claim_schema=NURSERY_CUE_ASSOCIATION_CLAIM_SCHEMA,
    result_schema=NURSERY_CUE_ASSOCIATION_RESULT_SCHEMA,
    complete_schema=NURSERY_CUE_ASSOCIATION_COMPLETE_SCHEMA,
    required_dependencies=NURSERY_CUE_ASSOCIATION_REQUIRED_DEPENDENCIES,
)
NURSERY_CUE_ASSOCIATION_V1_1_BINDING = _CueAssociationPublisherBinding(
    protocol_id=NURSERY_CUE_ASSOCIATION_V1_1_PROTOCOL_ID,
    experiment_id=NURSERY_CUE_ASSOCIATION_V1_1_EXPERIMENT_ID,
    command_id=NURSERY_CUE_ASSOCIATION_V1_1_COMMAND_ID,
    prereg=NURSERY_CUE_ASSOCIATION_V1_1_PREREG,
    output=NURSERY_CUE_ASSOCIATION_V1_1_OUTPUT,
    claim=NURSERY_CUE_ASSOCIATION_V1_1_CLAIM,
    package=NURSERY_CUE_ASSOCIATION_V1_1_PACKAGE,
    base_package=NURSERY_CUE_ASSOCIATION_PACKAGE,
    runner=NURSERY_CUE_ASSOCIATION_V1_1_RUNNER,
    validator=NURSERY_CUE_ASSOCIATION_V1_1_VALIDATOR,
    executable_python_paths=NURSERY_CUE_ASSOCIATION_V1_1_EXECUTABLE_PYTHON_PATHS,
    claim_id="nursery-cue-association-frontier-v1-1-scientific-execution",
    prereg_schema=(
        "nursery-cue-association-frontier-v1-1-scientific-preregistration-v1"
    ),
    claim_schema="nursery-cue-association-frontier-v1-1-execution-claim-v1",
    result_schema="nursery-cue-association-frontier-v1-1-result-v1",
    complete_schema="nursery-cue-association-frontier-v1-1-complete-v1",
    required_dependencies=NURSERY_CUE_ASSOCIATION_V1_1_REQUIRED_DEPENDENCIES,
)
NURSERY_CUE_ASSOCIATION_V1_2_BINDING = _CueAssociationPublisherBinding(
    protocol_id=NURSERY_CUE_ASSOCIATION_V1_2_PROTOCOL_ID,
    experiment_id=NURSERY_CUE_ASSOCIATION_V1_2_EXPERIMENT_ID,
    command_id=NURSERY_CUE_ASSOCIATION_V1_2_COMMAND_ID,
    prereg=NURSERY_CUE_ASSOCIATION_V1_2_PREREG,
    output=NURSERY_CUE_ASSOCIATION_V1_2_OUTPUT,
    claim=NURSERY_CUE_ASSOCIATION_V1_2_CLAIM,
    package=NURSERY_CUE_ASSOCIATION_V1_2_PACKAGE,
    base_package=NURSERY_CUE_ASSOCIATION_V1_1_PACKAGE,
    runner=NURSERY_CUE_ASSOCIATION_V1_2_RUNNER,
    validator=NURSERY_CUE_ASSOCIATION_V1_2_VALIDATOR,
    executable_python_paths=NURSERY_CUE_ASSOCIATION_V1_2_EXECUTABLE_PYTHON_PATHS,
    claim_id="nursery-cue-association-frontier-v1-2-scientific-execution",
    prereg_schema=(
        "nursery-cue-association-frontier-v1-2-scientific-preregistration-v1"
    ),
    claim_schema="nursery-cue-association-frontier-v1-2-execution-claim-v1",
    result_schema="nursery-cue-association-frontier-v1-2-result-v1",
    complete_schema="nursery-cue-association-frontier-v1-2-complete-v1",
    required_dependencies=NURSERY_CUE_ASSOCIATION_V1_2_REQUIRED_DEPENDENCIES,
)
_NURSERY_CUE_ASSOCIATION_BINDING_LOCK = threading.RLock()
NURSERY_CUE_ASSOCIATION_V1_4_PROTOCOL_ID = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_4_GOVERNED"
NURSERY_CUE_ASSOCIATION_V1_4_BINDING = _CueAssociationPublisherBinding(
    protocol_id=NURSERY_CUE_ASSOCIATION_V1_4_PROTOCOL_ID,
    experiment_id="NURSERY_CUE_ASSOCIATION_FRONTIER_V1_4",
    command_id="RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_4_SCIENTIFIC",
    prereg="experiments/lm_core/nursery_cue_association_frontier_v1_4/scientific_preregistration.json",
    output="experiments/lm_core/results/nursery_cue_association_frontier_v1_4/governed-v1-4",
    claim="experiments/lm_core/execution_leases/nursery_cue_association_frontier_v1_4/governed-v1-4.json",
    package="experiments.lm_core.nursery_cue_association_frontier_v1_4",
    base_package=NURSERY_CUE_ASSOCIATION_V1_2_PACKAGE,
    base_model_attribute="v1_2",
    prereg_status="source-only-unregistered",
    runner="experiments/lm_core/nursery_cue_association_frontier_v1_4/runner.py",
    validator="experiments/lm_core/nursery_cue_association_frontier_v1_4/validate_results.py",
    executable_python_paths=(
        *NURSERY_CUE_ASSOCIATION_V1_2_EXECUTABLE_PYTHON_PATHS,
        "experiments/lm_core/nursery_cue_association_frontier_v1_3/__init__.py",
        "experiments/lm_core/nursery_cue_association_frontier_v1_3/model.py",
        "experiments/lm_core/nursery_cue_association_frontier_v1_3/runner.py",
        "experiments/lm_core/nursery_cue_association_frontier_v1_4/__init__.py",
        "experiments/lm_core/nursery_cue_association_frontier_v1_4/model.py",
        "experiments/lm_core/nursery_cue_association_frontier_v1_4/runner.py",
        "experiments/lm_core/nursery_cue_association_frontier_v1_4/validate_results.py",
    ),
    claim_id="nursery-cue-association-frontier-v1-4-scientific-execution",
    prereg_schema="nursery-cue-association-frontier-v1-4-scientific-preregistration-v1",
    claim_schema="nursery-cue-association-frontier-v1-4-execution-claim-v1",
    result_schema="nursery-cue-association-frontier-v1-4-result-v1",
    complete_schema="nursery-cue-association-frontier-v1-4-complete-v1",
    required_dependencies=NURSERY_CUE_ASSOCIATION_V1_2_REQUIRED_DEPENDENCIES,
)
RECEIPT_ROOT = "experiments/lm_core/reconciliation/v2_receipts"
HEX64 = re.compile(r"^[0-9a-f]{64}$")
HEX40 = re.compile(r"^[0-9a-f]{40}$")
WORK_ID = re.compile(r"^lmw2-[0-9a-f]{32}$")
RUN_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,159}$")
JOURNAL_SCHEMA = "foundation-scientific-result-publication-journal-v1"
MANIFEST_SCHEMA = "foundation-scientific-result-manifest-v1"
INCIDENT_SCHEMA = "foundation-scientific-result-incident-v1"
MAX_OPERATIONAL_RECEIPT_BYTES = 2 * 1024 * 1024
MAX_PUBLISHER_STREAM_BYTES = 64 * 1024 * 1024
MAX_PUBLISHER_MANIFEST_BYTES = 128 * 1024 * 1024
MAX_CORPUS_FILES = 250_000
MAX_CORPUS_ENTRIES = MAX_CORPUS_FILES + 4_096
MAX_GIT_CORPUS_FILES = 10_000
MAX_GIT_CORPUS_BYTES = 2 * 1024**3
OPERATIONAL_RECEIPT_KEYS = {
    "actual_environment",
    "argv",
    "authority_commit",
    "authority_tree",
    "branch",
    "candidate_seal",
    "cleanup",
    "command_id",
    "command_outcome",
    "credit",
    "cwd",
    "duration_seconds",
    "execution_mode",
    "executor",
    "exit_code",
    "expected_environment_sha256",
    "finished_at",
    "git_status",
    "lean_cache",
    "lifecycle_errors",
    "model",
    "outcome",
    "provider",
    "receipt_kind",
    "receipt_sha256",
    "resources",
    "run_id",
    "schema_version",
    "session_id",
    "signal",
    "source_commit_after",
    "source_tree_after",
    "started_at",
    "stderr",
    "stderr_truncated",
    "stdout",
    "stdout_truncated",
    "timeout_seconds",
    "work_id",
    "work_spec_sha256",
    "worktree",
}
LEGACY_OPERATIONAL_RECEIPT_KEYS = OPERATIONAL_RECEIPT_KEYS - {"execution_mode"}
JOURNAL_STAGE_KEYS = {
    "prepared": {
        "credit",
        "manifest_sha256",
        "publisher_actor",
        "run_id",
        "runtime_receipt_file_sha256",
        "schema",
        "stage",
        "work_id",
        "work_spec_sha256",
    },
    "evidence_committed": {
        "credit",
        "evidence_commit",
        "evidence_tree",
        "manifest_sha256",
        "run_id",
        "schema",
        "stage",
        "work_id",
    },
    "receipt_planned": {
        "credit",
        "evidence_commit",
        "run_id",
        "run_receipt_path",
        "run_receipt_sha256",
        "schema",
        "stage",
        "work_id",
    },
    "receipt_committed": {
        "credit",
        "run_id",
        "run_receipt_commit",
        "run_receipt_sha256",
        "run_receipt_tree",
        "schema",
        "stage",
        "work_id",
    },
    "sealed": {
        "credit",
        "evidence_commit",
        "evidence_tree",
        "publisher_manifest_sha256",
        "result_review_required",
        "run_id",
        "run_receipt_commit",
        "run_receipt_sha256",
        "run_receipt_tree",
        "schema",
        "stage",
        "terminal_decision_required",
        "work_id",
    },
}


def _stable_bytes(value: Any) -> bytes:
    return work_objects.stable_json_bytes(value)


def _sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z")


def _run(
    argv: Sequence[str], cwd: Path, *, check: bool = True, binary: bool = False
) -> subprocess.CompletedProcess[Any]:
    result = subprocess.run(
        list(argv),
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=not binary,
        check=False,
    )
    if check and result.returncode != 0:
        stderr = result.stderr.decode(errors="replace") if binary else result.stderr
        stdout = result.stdout.decode(errors="replace") if binary else result.stdout
        detail = str(stderr).strip() or str(stdout).strip() or "no output"
        raise PublicationError(
            f"command failed ({result.returncode}): {' '.join(argv)}: {detail}"
        )
    return result


def _git(root: Path, *args: str) -> str:
    return str(_run(["git", *args], root).stdout).strip()


def _git_commit(root: Path, subject: str) -> None:
    _run(
        [
            "git",
            "-c",
            "core.hooksPath=/dev/null",
            "-c",
            "commit.gpgSign=false",
            "commit",
            "--no-gpg-sign",
            "-m",
            subject,
        ],
        root,
    )


def _git_common_directory(root: Path) -> Path:
    value = Path(_git(root, "rev-parse", "--git-common-dir"))
    return (value if value.is_absolute() else root / value).resolve(strict=True)


def _safe_relative(raw: str, label: str) -> PurePosixPath:
    if not isinstance(raw, str):
        raise PublicationError(f"{label} path is absent")
    path = PurePosixPath(raw)
    if path.is_absolute() or not path.parts or ".." in path.parts:
        raise PublicationError(f"{label} path escapes the repository")
    if path.as_posix() != raw or any(part in {"", "."} for part in path.parts):
        raise PublicationError(f"{label} path is not normalized")
    if len(raw.encode("utf-8")) > 2048 or any(character in raw for character in "\x00\r\n"):
        raise PublicationError(f"{label} path is not a bounded single-line path")
    return path


def _repo_path(root: Path, raw: str, label: str) -> Path:
    relative = _safe_relative(raw, label)
    root = root.resolve(strict=True)
    current = root
    for part in relative.parts:
        current = current / part
        if current.exists() or current.is_symlink():
            info = current.lstat()
            if stat.S_ISLNK(info.st_mode):
                raise PublicationError(f"{label} traverses a symlink")
    candidate = root.joinpath(*relative.parts)
    try:
        resolved_parent = candidate.parent.resolve(strict=True)
    except OSError as exc:
        raise PublicationError(f"{label} parent is unavailable") from exc
    if root not in (resolved_parent, *resolved_parent.parents):
        raise PublicationError(f"{label} parent escapes the repository")
    return candidate


def _prospective_repo_path(root: Path, raw: str, label: str) -> Path:
    """Resolve a normalized repository path without requiring its parent yet.

    Publication recovery must distinguish a durable plan written just before
    object-directory creation from a forged path.  Every existing component is
    still checked for symlinks; an absent suffix is returned only for a
    non-mutating existence probe.
    """

    relative = _safe_relative(raw, label)
    root = root.resolve(strict=True)
    candidate = root.joinpath(*relative.parts)
    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise PublicationError(f"{label} traverses a symlink")
        if not current.exists():
            return candidate
    return _repo_path(root, raw, label)


def _sealed_regular(path: Path, label: str) -> os.stat_result:
    try:
        info = path.stat(follow_symlinks=False)
    except OSError as exc:
        raise PublicationError(f"{label} is unavailable") from exc
    if (
        path.is_symlink()
        or not stat.S_ISREG(info.st_mode)
        or info.st_nlink != 1
        or info.st_mode & 0o222
    ):
        raise PublicationError(
            f"{label} is not a sealed singly linked regular file"
        )
    return info


def _strict_json_bytes(raw: bytes, label: str) -> Any:
    try:
        return work_objects.parse_json_bytes(raw, require_stable=False)
    except work_objects.WorkObjectError as exc:
        raise PublicationError(f"{label} is not strict JSON: {exc}") from exc


def _strict_json_file(
    path: Path,
    label: str,
    *,
    sealed: bool = True,
    max_bytes: int = MAX_PUBLISHER_MANIFEST_BYTES,
) -> dict[str, Any]:
    if sealed:
        info = _sealed_regular(path, label)
        if info.st_size > max_bytes:
            raise PublicationError(f"{label} exceeds its fixed byte ceiling")
    try:
        value = _strict_json_bytes(path.read_bytes(), label)
    except OSError as exc:
        raise PublicationError(f"cannot read {label}") from exc
    if not isinstance(value, dict):
        raise PublicationError(f"{label} is not a JSON object")
    return value


def _media_type(path: str) -> str:
    suffix = PurePosixPath(path).suffix.lower()
    if suffix in {".json", ".jsonl"}:
        return "application/json" if suffix == ".json" else "application/x-ndjson"
    if suffix in {".txt", ".log", ".md"}:
        return "text/plain; charset=utf-8"
    return "application/octet-stream"


def _artifact(root: Path, relative: str, *, sealed: bool = True) -> dict[str, Any]:
    path = _repo_path(root, relative, "artifact")
    if sealed:
        info = _sealed_regular(path, f"artifact {relative}")
    else:
        try:
            info = path.stat(follow_symlinks=False)
        except OSError as exc:
            raise PublicationError(f"artifact {relative} is unavailable") from exc
        if path.is_symlink() or not stat.S_ISREG(info.st_mode):
            raise PublicationError(f"artifact {relative} is not a regular file")
    return {
        "bytes": info.st_size,
        "media_type": _media_type(relative),
        "path": relative,
        "sha256": _sha256_file(path),
    }


def _artifact_without_media(artifact: Mapping[str, Any]) -> dict[str, Any]:
    return {key: artifact[key] for key in ("path", "sha256", "bytes")}


def _assert_artifact(root: Path, expected: Mapping[str, Any], label: str) -> dict[str, Any]:
    if set(expected) not in (
        {"path", "sha256", "bytes"},
        {"path", "sha256", "bytes", "media_type"},
    ):
        raise PublicationError(f"{label} artifact keys differ")
    observed = _artifact(root, str(expected.get("path")))
    for key in ("path", "sha256", "bytes"):
        if observed[key] != expected.get(key):
            raise PublicationError(f"{label} artifact {key} mismatch")
    return observed


def _git_blob_artifact(root: Path, revision: str, relative: str) -> dict[str, Any]:
    path = _safe_relative(relative, "Git input").as_posix()
    kind = _run(["git", "cat-file", "-t", f"{revision}:{path}"], root, check=False)
    if kind.returncode != 0:
        raise PublicationError(f"registered input is absent from Git: {path}")
    if str(kind.stdout).strip() != "blob":
        raise PublicationError(f"registered input is not one Git blob: {path}")
    shown = _run(["git", "show", f"{revision}:{path}"], root, binary=True)
    raw = bytes(shown.stdout)
    return {
        "bytes": len(raw),
        "media_type": _media_type(path),
        "path": path,
        "sha256": _sha256_bytes(raw),
    }


def _changed_paths(root: Path) -> list[str]:
    tracked = _run(
        ["git", "diff", "--name-only", "--no-renames", "-z", "HEAD"], root, binary=True
    ).stdout.split(b"\0")
    untracked = _run(
        ["git", "ls-files", "--others", "--exclude-standard", "-z"], root, binary=True
    ).stdout.split(b"\0")
    try:
        return sorted({item.decode("utf-8") for item in (*tracked, *untracked) if item})
    except UnicodeDecodeError as exc:
        raise PublicationError("execution worktree contains a non-UTF-8 path") from exc


def _write_exclusive(path: Path, value: Mapping[str, Any]) -> dict[str, Any]:
    record = dict(value)
    record["record_sha256"] = _sha256_bytes(_stable_bytes(record))
    raw = _stable_bytes(record)
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        descriptor = os.open(path, flags, 0o444)
    except FileExistsError as exc:
        raise PublicationError(f"append-only record already exists: {path.name}") from exc
    try:
        with os.fdopen(descriptor, "wb") as handle:
            os.fchmod(handle.fileno(), 0o444)
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        directory = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    except BaseException:
        # A residue is evidence.  Recovery must inspect it; never unlink here.
        raise
    return record


def _read_closed_record(path: Path, label: str) -> dict[str, Any]:
    value = _strict_json_file(path, label)
    digest = value.pop("record_sha256", None)
    if digest != _sha256_bytes(_stable_bytes(value)):
        raise PublicationError(f"{label} record digest mismatch")
    value["record_sha256"] = digest
    return value


def _validate_journal_record(
    value: Mapping[str, Any], stage: str, label: str
) -> None:
    expected = JOURNAL_STAGE_KEYS.get(stage)
    if expected is None or set(value) != {*expected, "record_sha256"}:
        raise PublicationError(f"{label} keys differ from the exact journal stage")
    if (
        value.get("schema") != JOURNAL_SCHEMA
        or value.get("stage") != stage
        or value.get("credit") is not False
        or WORK_ID.fullmatch(str(value.get("work_id"))) is None
        or RUN_ID.fullmatch(str(value.get("run_id"))) is None
        or HEX64.fullmatch(str(value.get("record_sha256"))) is None
    ):
        raise PublicationError(f"{label} authority envelope differs")
    for key, item in value.items():
        if key.endswith("_sha256") and HEX64.fullmatch(str(item)) is None:
            raise PublicationError(f"{label} contains an invalid digest: {key}")
        if (key.endswith("_commit") or key.endswith("_tree")) and HEX40.fullmatch(
            str(item)
        ) is None:
            raise PublicationError(f"{label} contains an invalid Git seal: {key}")
    if stage == "prepared" and (
        not isinstance(value.get("publisher_actor"), str)
        or not str(value.get("publisher_actor")).strip()
        or len(str(value.get("publisher_actor"))) > 128
    ):
        raise PublicationError(f"{label} contains an invalid publisher actor")
    if stage == "receipt_planned":
        _safe_relative(str(value.get("run_receipt_path")), f"{label} RunReceipt path")
    if stage == "sealed" and (
        value.get("result_review_required") is not True
        or value.get("terminal_decision_required") is not True
    ):
        raise PublicationError(f"{label} completion obligations differ")


def _publish_readonly(root: Path, relative: str, raw: bytes) -> Path:
    path = work_objects.publish_bytes_no_replace(
        root, _safe_relative(relative, "publication destination"), raw
    )
    os.chmod(path, 0o444, follow_symlinks=False)
    descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    parent = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(parent)
    finally:
        os.close(parent)
    _sealed_regular(path, f"published evidence {relative}")
    if path.read_bytes() != raw:
        raise PublicationError(f"published evidence changed: {relative}")
    return path


def _validate_operational_receipt(
    run_dir: Path,
    work_id: str,
    run_id: str,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
) -> tuple[
    dict[str, Any],
    bytes,
    dict[str, Any],
    dict[str, Any],
    dict[str, bytes],
]:
    receipt_path = run_dir / "receipt.json"
    receipt_info = _sealed_regular(receipt_path, "operational execution receipt")
    if receipt_info.st_size <= 0 or receipt_info.st_size > MAX_OPERATIONAL_RECEIPT_BYTES:
        raise PublicationError("operational execution receipt exceeds its fixed byte ceiling")
    raw = receipt_path.read_bytes()
    receipt = _strict_json_bytes(raw, "operational execution receipt")
    if not isinstance(receipt, dict):
        raise PublicationError("operational execution receipt is not an object")
    inner = dict(receipt)
    receipt_digest = inner.pop("receipt_sha256", None)
    if receipt_digest != _sha256_bytes(_stable_bytes(inner)):
        raise PublicationError("operational execution receipt self-digest mismatch")
    if frozenset(receipt) not in {
        frozenset(OPERATIONAL_RECEIPT_KEYS),
        frozenset(LEGACY_OPERATIONAL_RECEIPT_KEYS),
    }:
        raise PublicationError("operational execution receipt keys differ from custody v2")
    if (
        receipt.get("receipt_kind") != "operational_execution_v2"
        or receipt.get("schema_version") != 2
        or receipt.get("credit") is not False
    ):
        raise PublicationError("operational execution receipt predates scientific custody v2")
    execution_mode = receipt.get("execution_mode")
    protocol_id = spec.get("question", {}).get("protocol_evidence_id")
    legacy_ep = protocol_id == EP_V4_PROTOCOL_ID or (
        isinstance(protocol_id, str)
        and re.fullmatch(
            rf"{re.escape(EP_V4_PROTOCOL_ID)}_SUCCESSOR_[0-9]{{3}}_RECOVERY_ONCE",
            protocol_id,
        )
        is not None
    )
    if execution_mode is None:
        if not legacy_ep:
            raise PublicationError("operational execution receipt lacks an execution mode")
    elif execution_mode != "scientific_execution":
        raise PublicationError("result publication requires a scientific execution receipt")
    if receipt.get("work_id") != work_id or receipt.get("run_id") != run_id:
        raise PublicationError("operational execution identity mismatch")
    if receipt.get("work_spec_sha256") != spec.get("object_sha256"):
        raise PublicationError("operational execution names a stale WorkSpec")
    commands = [
        row for row in spec.get("exact_commands", [])
        if row.get("command_id") == receipt.get("command_id")
    ]
    if len(commands) != 1:
        raise PublicationError("operational receipt does not select one exact command")
    command = commands[0]
    if receipt.get("argv") != command.get("argv") or receipt.get("cwd") != command.get("cwd"):
        raise PublicationError("operational execution command drifted")
    environment = receipt.get("actual_environment")
    if not isinstance(environment, dict) or set(environment) != {"sha256", "variables"}:
        raise PublicationError("operational execution environment is absent")
    entries = research_executor.public_environment_entries(environment)
    if (
        environment.get("sha256") != command.get("environment_sha256")
        or receipt.get("expected_environment_sha256") != command.get("environment_sha256")
    ):
        raise PublicationError("operational execution environment differs from WorkSpec")
    executor = receipt.get("executor")
    producer = candidate.get("producer", {})
    if (
        not isinstance(executor, dict)
        or set(executor)
        != {"actor_id", "context_sha256", "execution_id", "role", "session_id"}
        or executor.get("role") != "executor"
        or executor.get("execution_id") != run_id
        or not isinstance(executor.get("actor_id"), str)
        or not executor["actor_id"].strip()
        or len(executor["actor_id"]) > 128
        or not isinstance(executor.get("session_id"), str)
        or not executor["session_id"].strip()
        or len(executor["session_id"]) > 128
        or HEX64.fullmatch(str(executor.get("context_sha256"))) is None
        or receipt.get("session_id") != executor.get("session_id")
    ):
        raise PublicationError("operational receipt lacks exact executor custody")
    if (
        not isinstance(receipt.get("provider"), str)
        or not receipt["provider"]
        or len(receipt["provider"]) > 128
        or not isinstance(receipt.get("model"), str)
        or not receipt["model"]
        or len(receipt["model"]) > 128
    ):
        raise PublicationError("operational executor provider/model custody is absent")
    if (
        executor.get("actor_id") == producer.get("actor_id")
        or executor.get("session_id") == producer.get("session_id")
    ):
        raise PublicationError("scientific executor is not separate from Candidate producer")
    if receipt.get("candidate_seal") != {"status": "not_attempted"}:
        raise PublicationError("scientific executor attempted to produce a Candidate")
    if (
        receipt.get("outcome") != "passed"
        or receipt.get("command_outcome") != "passed"
        or type(receipt.get("exit_code")) is not int
        or receipt["exit_code"] != 0
        or receipt.get("signal") is not None
    ):
        raise PublicationError("scientific command did not complete successfully")
    if receipt.get("stdout_truncated") is not False or receipt.get("stderr_truncated") is not False:
        raise PublicationError("scientific command stream was truncated")
    cleanup = receipt.get("cleanup", {})
    if (
        set(cleanup)
        != {
            "activity_stopped",
            "errors",
            "handoff",
            "handoff_event",
            "handoff_event_committed",
        }
        or cleanup.get("handoff_event_committed") is not True
        or cleanup.get("activity_stopped") is not True
        or cleanup.get("handoff") is not True
        or cleanup.get("errors") != []
        or receipt.get("lifecycle_errors") != []
        or receipt.get("lean_cache") != {"status": "not_required"}
    ):
        raise PublicationError("scientific executor custody did not close cleanly")
    resources = receipt.get("resources")
    timeout = receipt.get("timeout_seconds")
    duration = receipt.get("duration_seconds")
    if (
        not isinstance(resources, dict)
        or set(resources) != {"wall_seconds", "cpu_seconds", "peak_rss_bytes"}
        or type(resources.get("peak_rss_bytes")) is not int
        or not 0 <= resources["peak_rss_bytes"] <= 2**63 - 1
        or type(timeout) not in (int, float)
        or not math.isfinite(float(timeout))
        or not 0 < float(timeout) <= 172_800
        or type(duration) not in (int, float)
        or not math.isfinite(float(duration))
        or not 0 <= float(duration) <= float(timeout) + 3_600
        or any(
            type(resources.get(key)) not in (int, float)
            or not math.isfinite(float(resources[key]))
            or not 0 <= float(resources[key]) <= 10**9
            for key in ("wall_seconds", "cpu_seconds")
        )
        or float(resources["wall_seconds"]) > float(timeout) + 3_600
    ):
        raise PublicationError("scientific runtime resource seal is absent")
    if any(
        HEX40.fullmatch(str(receipt.get(field))) is None
        for field in (
            "authority_commit",
            "authority_tree",
            "source_commit_after",
            "source_tree_after",
        )
    ):
        raise PublicationError("operational Git seal is not an exact object ID")
    started = _parse_time(receipt.get("started_at"), "execution start")
    finished = _parse_time(receipt.get("finished_at"), "execution finish")
    if finished < started:
        raise PublicationError("operational execution finish precedes start")
    stream_artifacts: dict[str, Any] = {}
    stream_bytes: dict[str, bytes] = {}
    for name in ("stdout", "stderr"):
        path = run_dir / f"{name}.txt"
        expected = receipt.get(name)
        try:
            expected_path = Path(str(expected.get("path"))).resolve(strict=True)
        except (AttributeError, OSError):
            expected_path = Path("/")
        if not isinstance(expected, dict) or expected_path != path.resolve(strict=True):
            raise PublicationError(f"operational {name} path is not run-local")
        if set(expected) != {"bytes", "path", "sha256"}:
            raise PublicationError(f"operational {name} artifact keys differ")
        if (
            type(expected.get("bytes")) is not int
            or expected["bytes"] < 0
            or expected["bytes"] > MAX_PUBLISHER_STREAM_BYTES
            or HEX64.fullmatch(str(expected.get("sha256"))) is None
        ):
            raise PublicationError(f"operational {name} artifact seal differs")
        info = _sealed_regular(path, f"operational {name}")
        if info.st_size > MAX_PUBLISHER_STREAM_BYTES:
            raise PublicationError(f"operational {name} exceeds publisher stream ceiling")
        captured = path.read_bytes()
        if (
            len(captured) != expected.get("bytes")
            or _sha256_bytes(captured) != expected.get("sha256")
        ):
            raise PublicationError(f"operational {name} seal mismatch")
        stream_bytes[name] = captured
        stream_artifacts[name] = {
            "bytes": expected["bytes"],
            "media_type": "text/plain; charset=utf-8",
            "sha256": expected["sha256"],
        }
    return (
        receipt,
        raw,
        {"command": command, "environment": entries},
        stream_artifacts,
        stream_bytes,
    )


def _validate_operational_source_seal(
    worktree: Path,
    receipt: Mapping[str, Any],
) -> dict[str, Any]:
    """Admit only the executor's one exact custody-close commit after authority."""

    authority_commit = str(receipt.get("authority_commit"))
    authority_tree = str(receipt.get("authority_tree"))
    source_commit = str(receipt.get("source_commit_after"))
    source_tree = str(receipt.get("source_tree_after"))
    if (
        _git(worktree, "rev-parse", f"{authority_commit}^{{tree}}") != authority_tree
        or _git(worktree, "rev-parse", f"{source_commit}^{{tree}}") != source_tree
    ):
        raise PublicationError("operational authority/source commit-tree seal mismatch")
    if _run(
        ["git", "merge-base", "--is-ancestor", authority_commit, source_commit],
        worktree,
        check=False,
    ).returncode != 0:
        raise PublicationError("operational source commit does not descend from authority")
    if _run(
        ["git", "merge-base", "--is-ancestor", source_commit, "HEAD"],
        worktree,
        check=False,
    ).returncode != 0:
        raise PublicationError("operational source commit is not in publication ancestry")

    cleanup = receipt.get("cleanup", {})
    event = cleanup.get("handoff_event")
    event_committed = cleanup.get("handoff_event_committed")
    if event is None and event_committed is None:
        raise PublicationError("operational custody-close event is absent")
    if not isinstance(event, str) or event_committed is not True:
        raise PublicationError("executor custody-close event is not committed exactly")
    event_relative = _safe_relative(event, "executor custody-close event").as_posix()
    parents = _git(worktree, "rev-list", "--parents", "-n", "1", source_commit).split()
    if len(parents) != 2 or parents[1] != authority_commit:
        raise PublicationError("executor custody-close is not one direct authority child")
    if _git(worktree, "show", "-s", "--format=%s", source_commit) != (
        f"research: close execution {receipt['run_id']}"
    ):
        raise PublicationError("executor custody-close commit subject drifted")
    changed = _run(
        [
            "git",
            "diff",
            "--name-only",
            "--no-renames",
            "-z",
            authority_commit,
            source_commit,
        ],
        worktree,
        binary=True,
    ).stdout.split(b"\0")
    try:
        changed_paths = sorted(item.decode("utf-8") for item in changed if item)
    except UnicodeDecodeError as exc:
        raise PublicationError("custody-close commit contains a non-UTF-8 path") from exc
    if changed_paths != [event_relative]:
        raise PublicationError("executor custody-close commit changed non-event source")
    if not event_relative.startswith("program/events/") or not event_relative.endswith(".json"):
        raise PublicationError("executor custody-close leaf is not a Foundation event")
    event_artifact = _git_blob_artifact(worktree, source_commit, event_relative)
    event_raw = _run(
        ["git", "show", f"{source_commit}:{event_relative}"], worktree, binary=True
    ).stdout
    event_value = _strict_json_bytes(event_raw, "executor custody-close event")
    if not isinstance(event_value, dict) or event_raw != _stable_bytes(event_value):
        raise PublicationError("executor custody-close event is not canonical Foundation JSON")
    if set(event_value) != {
        "actor",
        "at",
        "branch",
        "commit",
        "content_sha256",
        "id",
        "kind",
        "packet",
        "payload",
        "schema_version",
    }:
        raise PublicationError("executor custody-close event keys differ")
    core = {
        key: value
        for key, value in event_value.items()
        if key not in {"id", "content_sha256", "_path"}
    }
    digest = _sha256_bytes(_stable_bytes(core))
    event_id = event_value.get("id")
    payload = event_value.get("payload")
    executor = receipt["executor"]
    event_at = _parse_time(event_value.get("at"), "executor handoff time")
    started_at = _parse_time(receipt.get("started_at"), "execution start")
    finished_at = _parse_time(receipt.get("finished_at"), "execution finish")
    event_stamp = event_at.strftime("%Y%m%dT%H%M%SZ")
    if (
        event_value.get("schema_version") != 1
        or event_value.get("kind") != "handoff"
        or event_value.get("packet") != "LM-CORE-RIG"
        or event_value.get("actor") != executor.get("actor_id")
        or event_value.get("branch") != receipt.get("branch")
        or event_value.get("commit") != authority_commit
        or not started_at <= event_at <= finished_at
        or event_value.get("content_sha256") != digest
        or not isinstance(event_id, str)
        or event_relative != f"program/events/{event_id}.json"
        or not event_id.startswith(f"{event_stamp}-LM-CORE-RIG-handoff-")
        or not event_id.endswith(f"-handoff-{digest[:12]}")
        or not isinstance(payload, dict)
        or set(payload)
        != {
            "dirty_paths",
            "model",
            "next_actions",
            "provider",
            "role",
            "session",
            "status",
            "summary",
            "validation",
        }
        or payload.get("model") != receipt.get("model")
        or payload.get("provider") != receipt.get("provider")
        or payload.get("role") != "executor"
        or payload.get("session") != executor.get("session_id")
        or payload.get("status") != "complete"
        or payload.get("summary") != f"researchctl run {receipt['run_id']}: passed"
        or payload.get("validation") != [f"command={receipt['command_id']}"]
        or payload.get("next_actions") != []
        or receipt.get("git_status") != payload.get("dirty_paths")
    ):
        raise PublicationError("executor custody-close event content differs")
    event_value["_artifact"] = event_artifact
    return event_value


def _validate_handoff_dirty_paths(
    handoff: Mapping[str, Any], protocol: "ProtocolResult"
) -> None:
    dirty = handoff.get("payload", {}).get("dirty_paths")
    if not isinstance(dirty, list) or not dirty:
        raise PublicationError("executor handoff did not observe scientific output")
    roots: list[PurePosixPath] = []
    for row in dirty:
        if not isinstance(row, str) or not row.startswith("?? "):
            raise PublicationError("executor handoff contains a tracked or malformed dirty path")
        raw = row[3:]
        if raw.endswith("/"):
            raw = raw[:-1]
        roots.append(_safe_relative(raw, "executor handoff dirty path"))
    expected = [
        PurePosixPath(protocol.output_directory),
        PurePosixPath(str(protocol.lease_claim["path"])),
    ]
    if any(not any(root == path or root in path.parents for path in expected) for root in roots):
        raise PublicationError("executor handoff observed an unrelated dirty root")
    if any(not any(root == path or root in path.parents for root in roots) for path in expected):
        raise PublicationError("executor handoff does not cover output and lease claim")


@dataclass(frozen=True)
class ProtocolResult:
    output_directory: str
    lease_claim: dict[str, Any]
    source_manifest: dict[str, Any]
    primary_result: dict[str, Any]
    completion: dict[str, Any]
    corpus_inventory: tuple[dict[str, Any], ...]
    corpus_bytes: int
    max_output_bytes: int
    protocol_seals: dict[str, Any]


def _require_git_sized_corpus(protocol: ProtocolResult) -> None:
    if (
        len(protocol.corpus_inventory) > MAX_GIT_CORPUS_FILES
        or protocol.corpus_bytes > MAX_GIT_CORPUS_BYTES
    ):
        raise PublicationError(
            "bulk scientific corpus requires a verified external content-addressed archive; "
            "Git is the authority ledger, not the corpus warehouse"
        )


ProtocolAdapter = Callable[
    [Path, Mapping[str, Any], Mapping[str, Any], Mapping[str, Any], Mapping[str, Any]],
    ProtocolResult,
]
PROTOCOL_ADAPTERS: dict[str, ProtocolAdapter] = {}


def _protocol_adapter(protocol_id: str) -> ProtocolAdapter:
    direct = PROTOCOL_ADAPTERS.get(protocol_id)
    if direct is not None:
        return direct
    successor = re.fullmatch(
        rf"{re.escape(EP_V4_PROTOCOL_ID)}_SUCCESSOR_[0-9]{{3}}_RECOVERY_ONCE",
        protocol_id,
    )
    base = PROTOCOL_ADAPTERS.get(EP_V4_PROTOCOL_ID)
    if successor is None or base is None:
        raise PublicationError("scientific WorkSpec has no reviewed result-publisher adapter")
    return base


def _load_module(path: Path, stem: str) -> Any:
    name = f"foundation_result_publisher_{stem}_{_sha256_bytes(str(path).encode())[:12]}"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise PublicationError(f"cannot load governed protocol module {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    module_dir = str(path.parent)
    sys.path.insert(0, module_dir)
    try:
        spec.loader.exec_module(module)
    except Exception as exc:
        detail = str(exc).strip() or type(exc).__name__
        raise PublicationError(f"cannot load governed protocol module {path}: {detail}") from exc
    finally:
        try:
            sys.path.remove(module_dir)
        except ValueError:  # pragma: no cover - defensive import cleanup
            pass
    return module


def _parse_env_argv(argv: Sequence[str]) -> tuple[dict[str, str], int]:
    if not argv or argv[0] != "/usr/bin/env":
        raise PublicationError("EP V4 command does not use the governed /usr/bin/env envelope")
    values: dict[str, str] = {}
    index = 1
    assignment = re.compile(r"^([A-Z_][A-Z0-9_]*)=(.*)$")
    while index < len(argv):
        match = assignment.fullmatch(argv[index])
        if match is None:
            break
        if match.group(1) in values:
            raise PublicationError("EP V4 command duplicates an environment assignment")
        values[match.group(1)] = match.group(2)
        index += 1
    return values, index


def _inventory_tree(
    output: Path,
    output_relative: str,
    *,
    allowed_directories: set[str] | None = None,
) -> list[dict[str, Any]]:
    if output.is_symlink() or not output.is_dir():
        raise PublicationError("authorized scientific output is not a regular directory")
    rows: list[dict[str, Any]] = []
    pending = [output]
    entry_count = 0
    while pending:
        directory = pending.pop()
        names: list[str] = []
        try:
            with os.scandir(directory) as entries:
                for entry in entries:
                    entry_count += 1
                    if entry_count > MAX_CORPUS_ENTRIES:
                        raise PublicationError(
                            "scientific corpus exceeds the bounded entry census"
                        )
                    names.append(entry.name)
        except OSError as exc:
            raise PublicationError("cannot enumerate the scientific corpus") from exc
        for name in sorted(names, reverse=True):
            path = directory / name
            relative = path.relative_to(output).as_posix()
            _safe_relative(relative, "scientific corpus entry")
            info = path.stat(follow_symlinks=False)
            if path.is_symlink():
                raise PublicationError(f"scientific corpus contains a symlink: {relative}")
            if stat.S_ISDIR(info.st_mode):
                if (
                    allowed_directories is not None
                    and relative not in allowed_directories
                ):
                    raise PublicationError(
                        f"scientific corpus contains an unexpected directory: {relative}"
                    )
                pending.append(path)
                continue
            if not stat.S_ISREG(info.st_mode):
                raise PublicationError(f"scientific corpus contains a special file: {relative}")
            if info.st_nlink != 1 or info.st_mode & 0o222:
                raise PublicationError(
                    f"scientific corpus contains a linked or mutable file: {relative}"
                )
            if len(rows) >= MAX_CORPUS_FILES:
                raise PublicationError("scientific corpus exceeds the file-count ceiling")
            repository_path = f"{output_relative.rstrip('/')}/{relative}"
            rows.append(
                {
                    "bytes": info.st_size,
                    "path": repository_path,
                    "relative_path": relative,
                    "sha256": _sha256_file(path),
                }
            )
    if not rows:
        raise PublicationError("scientific corpus is empty")
    return sorted(rows, key=lambda row: row["relative_path"])


def _parse_time(value: Any, label: str) -> dt.datetime:
    if not isinstance(value, str) or not value.endswith("Z"):
        raise PublicationError(f"{label} is not canonical UTC")
    try:
        parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise PublicationError(f"{label} is not ISO-8601") from exc
    if parsed.tzinfo is None or parsed.utcoffset() != dt.timedelta(0):
        raise PublicationError(f"{label} is not UTC")
    return parsed


def _validate_ep_v4(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    dependencies = list(spec.get("dependencies", []))
    if len(dependencies) != 1:
        raise PublicationError("EP V4 scientific WorkSpec must have one engineering dependency")
    dependency = dependencies[0]
    argv = list(command.get("argv", []))
    launch, wrapper_index = _parse_env_argv(argv)
    required_launch = {
        "EP_V4_ENGINEERING_DECISION_SHA256",
        "EP_V4_SCIENTIFIC_DISPLAY_ID",
        "EP_V4_LEASE_ID",
        "EP_V4_LEASE_NONCE",
        "EP_V4_LEASE_NOT_BEFORE_UTC",
        "EP_V4_LEASE_EXPIRES_AT_UTC",
        "OMP_NUM_THREADS",
        "OPENBLAS_NUM_THREADS",
        "MKL_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
        "NUMEXPR_NUM_THREADS",
    }
    if set(launch) != required_launch:
        raise PublicationError("EP V4 launch environment keys differ from the governed envelope")
    if any(launch[key] != "1" for key in required_launch if key.endswith("THREADS")):
        raise PublicationError("EP V4 launch is not single-thread pinned")
    if launch["EP_V4_ENGINEERING_DECISION_SHA256"] != dependency.get("decision_sha256"):
        raise PublicationError("EP V4 launch names the wrong engineering Decision")
    if launch["EP_V4_SCIENTIFIC_DISPLAY_ID"] != spec.get("display_id"):
        raise PublicationError("EP V4 launch display ID drifted")
    nonce = launch["EP_V4_LEASE_NONCE"]
    if HEX64.fullmatch(nonce) is None:
        raise PublicationError("EP V4 lease nonce is not 32 lowercase-hex bytes")
    if launch["EP_V4_LEASE_ID"] != f"ep-v4-{nonce}":
        raise PublicationError("EP V4 lease ID does not derive from its nonce")
    if wrapper_index + 5 > len(argv) or argv[wrapper_index] != (
        "experiments/lm_core/run_exact_python.sh"
    ):
        raise PublicationError("EP V4 exact runtime wrapper drifted")
    authorization_relative = argv[-3]
    authorization_sha256 = argv[-2]
    output_relative = argv[-1]
    if HEX64.fullmatch(authorization_sha256) is None:
        raise PublicationError("EP V4 authorization digest is malformed")
    if output_relative != f"{EP_V4_OUTPUT_ROOT}/{nonce}":
        raise PublicationError("EP V4 output path is not nonce-derived")
    claim_relative = f"{EP_V4_LEASE_ROOT}/{nonce}.json"
    authorization_path = _repo_path(worktree, authorization_relative, "EP V4 authorization")
    authorization_artifact = _git_blob_artifact(
        worktree, str(receipt["authority_commit"]), authorization_relative
    )
    if (
        authorization_artifact["sha256"] != authorization_sha256
        or authorization_path.read_bytes()
        != _run(
            ["git", "show", f"{receipt['authority_commit']}:{authorization_relative}"],
            worktree,
            binary=True,
        ).stdout
    ):
        raise PublicationError("EP V4 authorization is not Git-sealed byte-exact")

    common_relative = "experiments/lm_core/two_slot_delay_covariance_v4/common.py"
    common_path = _repo_path(worktree, common_relative, "EP V4 governed validator")
    common_committed = _run(
        ["git", "show", f"{receipt['authority_commit']}:{common_relative}"],
        worktree,
        binary=True,
    ).stdout
    if common_path.read_bytes() != common_committed:
        raise PublicationError("EP V4 governed validator differs from execution authority")
    common = _load_module(common_path, "ep_v4_common")
    old_environment = {key: os.environ.get(key) for key in launch}
    try:
        os.environ.update(launch)
        authorization = common.validate_authorization(
            authorization_path,
            authorization_sha256,
            expected_output=_repo_path(worktree, output_relative, "EP V4 output"),
            verify_runtime_environment=False,
            post_execution=True,
        )
    except Exception as exc:
        detail = str(exc).strip() or type(exc).__name__
        raise PublicationError(
            f"EP V4 governed post-execution seal failed: {detail}"
        ) from exc
    finally:
        for key, value in old_environment.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value

    if authorization.work_spec.get("object_sha256") != spec.get("object_sha256"):
        raise PublicationError("EP V4 authorization selected a different scientific WorkSpec")
    if authorization.decision.get("object_sha256") != dependency.get("decision_sha256"):
        raise PublicationError("EP V4 authorization selected a different engineering Decision")
    claim = _artifact(worktree, claim_relative)
    claim_value = _strict_json_file(
        _repo_path(worktree, claim_relative, "EP V4 lease claim"),
        "EP V4 lease claim",
        max_bytes=2 * 1024 * 1024,
    )
    required_claim_bindings = {
        "authorization_sha256": authorization_sha256,
        "lease_id": launch["EP_V4_LEASE_ID"],
        "lease_nonce": nonce,
        "engineering_work_id": dependency.get("work_id"),
        "engineering_work_spec_sha256": dependency.get("work_spec_sha256"),
        "engineering_decision_sha256": dependency.get("decision_sha256"),
        "work_id": spec.get("work_id"),
        "work_spec_sha256": spec.get("object_sha256"),
        "output_directory": output_relative,
    }
    if any(claim_value.get(key) != value for key, value in required_claim_bindings.items()):
        raise PublicationError("EP V4 lease claim authority bindings differ")
    not_before = _parse_time(launch["EP_V4_LEASE_NOT_BEFORE_UTC"], "lease not-before")
    expires = _parse_time(launch["EP_V4_LEASE_EXPIRES_AT_UTC"], "lease expiry")
    started = _parse_time(receipt.get("started_at"), "execution start")
    finished = _parse_time(receipt.get("finished_at"), "execution finish")
    if not (not_before <= started <= finished <= expires):
        raise PublicationError("EP V4 execution falls outside its exact lease window")

    output = _repo_path(worktree, output_relative, "EP V4 output")
    inventory = _inventory_tree(
        output,
        output_relative,
        allowed_directories={"blobs", "chunks"},
    )
    if len(inventory) > MAX_CORPUS_FILES:
        raise PublicationError("EP V4 corpus exceeds the publisher file-count ceiling")
    by_relative = {row["relative_path"]: row for row in inventory}
    required_names = {"output-manifest.json", "terminal-results.json", "COMPLETE.json"}
    if not required_names <= set(by_relative):
        raise PublicationError("EP V4 completed corpus lacks a terminal seal")
    source_manifest_path = output / "output-manifest.json"
    source_manifest_value = _strict_json_file(
        source_manifest_path,
        "EP V4 output manifest",
        max_bytes=MAX_PUBLISHER_MANIFEST_BYTES,
    )
    result_value = _strict_json_file(
        output / "terminal-results.json",
        "EP V4 terminal result",
        max_bytes=MAX_PUBLISHER_MANIFEST_BYTES,
    )
    completion_value = _strict_json_file(
        output / "COMPLETE.json", "EP V4 completion", max_bytes=2 * 1024 * 1024
    )
    for path, value, label in (
        (source_manifest_path, source_manifest_value, "output manifest"),
        (output / "terminal-results.json", result_value, "terminal result"),
        (output / "COMPLETE.json", completion_value, "completion"),
    ):
        if path.read_bytes() != common.jcs_bytes(value) + b"\n":
            raise PublicationError(f"EP V4 {label} is not canonical JCS plus newline")
    if set(source_manifest_value) != {
        "schema",
        "result_path",
        "result_sha256",
        "files",
        "file_count",
        "covered_bytes",
        "exclusions",
        "credit",
    } or source_manifest_value.get("schema") != "two-slot-delay-covariance-v4-output-manifest-v1":
        raise PublicationError("EP V4 output manifest envelope drifted")
    if set(completion_value) != {
        "schema",
        "terminal_status",
        "result_sha256",
        "output_manifest_sha256",
        "credit",
    } or completion_value.get("schema") != "two-slot-delay-covariance-v4-complete-v1":
        raise PublicationError("EP V4 completion envelope drifted")
    result_keys = {
        "schema",
        "authorization_sha256",
        "work_id",
        "work_spec_sha256",
        "decision_sha256",
        "freeze_sha256",
        "seed_manifest_sha256",
        "hostile_contract_mutants_rejected",
        "claim_ceiling",
        "scientific_credit",
        "ep_refinement_status",
        "terminal_status",
        "validation_failure",
        "seed_rows_consumed",
        "validator_sentinels",
        "gate_receipts",
        "unit_metrics",
        "comparisons",
        "family_pass",
    }
    allowed_terminal = {
        "SUPPORTED-ADJOINT-TOY",
        "SUPPORTED-TOY",
        "NEGATIVE",
        "INVALID-ENVIRONMENT",
        "INVALID-SEED",
        "INVALID-EXECUTION",
        "INVALID-WRITE",
        "INVALID-RECIPROCITY",
        "INVALID-VALIDATOR",
    }
    if (
        set(result_value) != result_keys
        or result_value.get("schema") != "two-slot-delay-covariance-v4-results-v1"
        or result_value.get("terminal_status") not in allowed_terminal
        or result_value.get("hostile_contract_mutants_rejected") != 36
    ):
        raise PublicationError("EP V4 terminal result envelope drifted")
    if source_manifest_value.get("credit") is not False:
        raise PublicationError("EP V4 source manifest claims credit")
    if completion_value.get("credit") is not False:
        raise PublicationError("EP V4 completion claims credit")
    if result_value.get("scientific_credit") is not False:
        raise PublicationError("EP V4 terminal result claims scientific credit")
    expected_result_bindings = {
        "authorization_sha256": authorization_sha256,
        "work_id": spec.get("work_id"),
        "work_spec_sha256": spec.get("object_sha256"),
        "decision_sha256": dependency.get("decision_sha256"),
    }
    if any(result_value.get(key) != value for key, value in expected_result_bindings.items()):
        raise PublicationError("EP V4 terminal result authority bindings differ")
    governed_bindings = authorization.value.get("bindings", {})
    freeze_relative = governed_bindings.get("freeze_path")
    if not isinstance(freeze_relative, str):
        raise PublicationError("EP V4 authorization has no governed freeze path")
    freeze_artifact = _artifact(worktree, freeze_relative)
    if freeze_artifact["sha256"] != governed_bindings.get("freeze_sha256"):
        raise PublicationError("EP V4 governed freeze digest differs")
    freeze_value = _strict_json_file(
        _repo_path(worktree, freeze_relative, "EP V4 freeze"),
        "EP V4 freeze",
        max_bytes=2 * 1024 * 1024,
    )
    scientific_claim_ceiling = freeze_value.get("claim_ceiling")
    claims = spec.get("claim_ceiling", [])
    scientific_statement = (
        claims[0].get("statement")
        if isinstance(claims, list) and len(claims) == 1 and isinstance(claims[0], dict)
        else None
    )
    if (
        not isinstance(scientific_claim_ceiling, dict)
        or set(scientific_claim_ceiling) != {"maximum", "forbidden"}
        or authorization.value.get("claim_ceiling", {}).get("forbidden")
        != scientific_claim_ceiling.get("forbidden")
        or authorization.value.get("claim_ceiling", {}).get("scientific_maximum")
        != scientific_statement
    ):
        raise PublicationError("EP V4 scientific claim-ceiling projection differs")
    if (
        result_value.get("freeze_sha256") != governed_bindings.get("freeze_sha256")
        or result_value.get("seed_manifest_sha256")
        != governed_bindings.get("seed_manifest_sha256")
        or result_value.get("claim_ceiling") != scientific_claim_ceiling
        or result_value.get("ep_refinement_status") != "UNASSESSED"
    ):
        raise PublicationError("EP V4 terminal result governed contract bindings differ")
    source_rows = source_manifest_value.get("files")
    if not isinstance(source_rows, list):
        raise PublicationError("EP V4 source manifest has no file inventory")
    normalized_source: list[dict[str, Any]] = []
    for row in source_rows:
        if not isinstance(row, dict) or set(row) != {"path", "sha256", "bytes"}:
            raise PublicationError("EP V4 source manifest contains a malformed file row")
        relative = _safe_relative(str(row.get("path")), "EP V4 source-manifest file").as_posix()
        normalized_source.append(
            {"path": relative, "sha256": row.get("sha256"), "bytes": row.get("bytes")}
        )
    if normalized_source != sorted(normalized_source, key=lambda row: row["path"]):
        raise PublicationError("EP V4 source manifest inventory is not ordered")
    if len({row["path"] for row in normalized_source}) != len(normalized_source):
        raise PublicationError("EP V4 source manifest inventory repeats a path")
    exclusions = source_manifest_value.get("exclusions")
    if exclusions != ["output-manifest.json", "COMPLETE.json"]:
        raise PublicationError("EP V4 source manifest exclusions drifted")
    actual_source = [
        {
            "path": row["relative_path"],
            "sha256": row["sha256"],
            "bytes": row["bytes"],
        }
        for row in inventory
        if row["relative_path"] not in set(exclusions)
    ]
    if normalized_source != actual_source:
        raise PublicationError("EP V4 source manifest does not exactly cover the corpus")
    if source_manifest_value.get("file_count") != len(actual_source):
        raise PublicationError("EP V4 source manifest count mismatch")
    if source_manifest_value.get("covered_bytes") != sum(row["bytes"] for row in actual_source):
        raise PublicationError("EP V4 source manifest byte total mismatch")
    primary_row = by_relative["terminal-results.json"]
    manifest_row = by_relative["output-manifest.json"]
    completion_row = by_relative["COMPLETE.json"]
    if (
        source_manifest_value.get("result_path") != "terminal-results.json"
        or source_manifest_value.get("result_sha256") != primary_row["sha256"]
        or completion_value.get("result_sha256") != primary_row["sha256"]
        or completion_value.get("output_manifest_sha256") != manifest_row["sha256"]
        or completion_value.get("terminal_status") != result_value.get("terminal_status")
    ):
        raise PublicationError("EP V4 result/manifest/completion chain mismatch")
    max_output_bytes = authorization.value.get("bindings", {}).get("max_output_bytes")
    corpus_bytes = sum(row["bytes"] for row in inventory)
    if not isinstance(max_output_bytes, int) or max_output_bytes <= 0:
        raise PublicationError("EP V4 authorization has no finite output quota")
    if corpus_bytes > max_output_bytes:
        raise PublicationError("EP V4 corpus exceeds its authorized byte quota")
    return ProtocolResult(
        output_directory=output_relative,
        lease_claim=claim,
        source_manifest=_artifact(worktree, manifest_row["path"]),
        primary_result=_artifact(worktree, primary_row["path"]),
        completion=_artifact(worktree, completion_row["path"]),
        corpus_inventory=tuple(inventory),
        corpus_bytes=corpus_bytes,
        max_output_bytes=max_output_bytes,
        protocol_seals={
            "authorization": authorization_artifact,
            "engineering_authority": dict(dependency),
            "lease": {
                "expires_at_utc": launch["EP_V4_LEASE_EXPIRES_AT_UTC"],
                "lease_id": launch["EP_V4_LEASE_ID"],
                "nonce_sha256": _sha256_bytes(nonce.encode("ascii")),
                "not_before_utc": launch["EP_V4_LEASE_NOT_BEFORE_UTC"],
            },
            "protocol_id": EP_V4_PROTOCOL_ID,
        },
    )


PROTOCOL_ADAPTERS[EP_V4_PROTOCOL_ID] = _validate_ep_v4


def _validate_nursery_ep_v1(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    """Validate the compact governed Nursery transaction experiment."""

    dependencies = list(spec.get("dependencies", []))
    if len(dependencies) != 1 or dependencies[0].get("decision_sha256") is None:
        raise PublicationError("Nursery EP WorkSpec must bind one completed source Decision")
    expected_argv = [
        "experiments/lm_core/run_exact_python.sh",
        "experiments/lm_core/nursery_ep_associative_commit_v1/runner.py",
        "--mode", "governed",
        "--out-dir", NURSERY_EP_OUTPUT,
        "--lease-claim", NURSERY_EP_CLAIM,
    ]
    if command.get("argv") != expected_argv or command.get("cwd") != ".":
        raise PublicationError("Nursery EP governed command drifted")
    if spec.get("question", {}).get("protocol_evidence_id") != NURSERY_EP_PROTOCOL_ID:
        raise PublicationError("Nursery EP protocol identity drifted")
    claims = spec.get("claim_ceiling", [])
    if (
        not isinstance(claims, list)
        or len(claims) != 1
        or claims[0].get("claim_id") != "nursery-ep-associative-commit-v1-scientific-execution"
        or claims[0].get("max_rung") != 0
    ):
        raise PublicationError("Nursery EP scientific claim ceiling drifted")

    prereg_relative = "experiments/lm_core/nursery_ep_associative_commit_v1/scientific_preregistration.json"
    prereg_artifact = _git_blob_artifact(
        worktree, str(receipt["authority_commit"]), prereg_relative
    )
    prereg_path = _repo_path(worktree, prereg_relative, "Nursery EP preregistration")
    prereg = _strict_json_file(
        prereg_path,
        "Nursery EP preregistration",
        sealed=False,
        max_bytes=2 * 1024 * 1024,
    )
    if _sha256_file(prereg_path) != prereg_artifact["sha256"]:
        raise PublicationError("Nursery EP preregistration differs from its Git authority blob")
    if (
        prereg.get("protocol_evidence_id") != NURSERY_EP_PROTOCOL_ID
        or prereg.get("status") != "scientific-preregistered"
        or prereg.get("claim") != claims[0]
        or prereg.get("storage", {}).get("output_files_max") != 64
        or prereg.get("storage", {}).get("output_bytes_max") != 50_000_000
    ):
        raise PublicationError("Nursery EP preregistration bindings drifted")

    claim = _artifact(worktree, NURSERY_EP_CLAIM)
    claim_value = _strict_json_file(
        _repo_path(worktree, NURSERY_EP_CLAIM, "Nursery EP execution claim"),
        "Nursery EP execution claim",
        max_bytes=2 * 1024 * 1024,
    )
    if claim_value != {
        "credit": False,
        "experiment_id": "NURSERY_EP_ASSOCIATIVE_COMMIT_V1",
        "output_directory": NURSERY_EP_OUTPUT,
        "protocol_evidence_id": NURSERY_EP_PROTOCOL_ID,
        "preregistration_sha256": prereg_artifact["sha256"],
        "schema": "nursery-ep-associative-commit-v1-execution-claim-v1",
    }:
        raise PublicationError("Nursery EP execution claim differs")

    output = _repo_path(worktree, NURSERY_EP_OUTPUT, "Nursery EP output")
    allowed_dirs = {f"unit-{unit}" for unit in range(4)} | {
        f"unit-{unit}/checkpoints" for unit in range(4)
    }
    inventory = _inventory_tree(output, NURSERY_EP_OUTPUT, allowed_directories=allowed_dirs)
    if len(inventory) > 64:
        raise PublicationError("Nursery EP corpus exceeds its preregistered file ceiling")
    corpus_bytes = sum(row["bytes"] for row in inventory)
    if corpus_bytes > 50_000_000:
        raise PublicationError("Nursery EP corpus exceeds its preregistered byte ceiling")
    by_relative = {row["relative_path"]: row for row in inventory}
    required = {"result.json", "EXPERIMENT_JOURNAL.md", "output-manifest.json", "COMPLETE.json"}
    if not required <= set(by_relative):
        raise PublicationError("Nursery EP corpus lacks a terminal seal")
    result = _strict_json_file(output / "result.json", "Nursery EP result", max_bytes=50_000_000)
    manifest = _strict_json_file(
        output / "output-manifest.json", "Nursery EP output manifest", max_bytes=50_000_000
    )
    completion = _strict_json_file(output / "COMPLETE.json", "Nursery EP completion", max_bytes=2 * 1024 * 1024)
    for path, value, label in (
        (output / "result.json", result, "result"),
        (output / "output-manifest.json", manifest, "output manifest"),
        (output / "COMPLETE.json", completion, "completion"),
    ):
        compact = (
            json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
            + "\n"
        ).encode("utf-8")
        if path.read_bytes() != compact:
            raise PublicationError(f"Nursery EP {label} is not stable JSON")
    token = result.get("terminal_token")
    if (
        result.get("schema") != "nursery-ep-associative-commit-v1-result-v1"
        or result.get("experiment_id") != "NURSERY_EP_ASSOCIATIVE_COMMIT_V1"
        or result.get("governed") is not True
        or result.get("status") != "scientific_execution_complete"
        or result.get("scientific_credit") is not False
        or token not in {"SUPPORTED-TRANSACTIONAL-ASSOCIATIVE-COMMIT", "NEGATIVE"}
        or result.get("preregistration", {}).get("sha256") != prereg_artifact["sha256"]
        or bool(result.get("summary", {}).get("passed"))
        != (token == "SUPPORTED-TRANSACTIONAL-ASSOCIATIVE-COMMIT")
    ):
        raise PublicationError("Nursery EP terminal result envelope drifted")
    predicates = result.get("summary", {}).get("predicates", {})
    if not isinstance(predicates, dict) or set(predicates) != {
        "abort_exact", "final_retention", "interference_bound", "new_association",
        "no_write_control", "one_sided_not_covariance", "outside_scope_exact",
        "query_read_only", "restart_exact", "simultaneous_covariance", "single_owner",
    }:
        raise PublicationError("Nursery EP endpoint predicate set drifted")
    exclusions = ["output-manifest.json", "COMPLETE.json"]
    source_rows = manifest.get("files")
    actual_rows = [
        {"bytes": row["bytes"], "path": row["relative_path"], "sha256": row["sha256"]}
        for row in inventory
        if row["relative_path"] not in exclusions
    ]
    if (
        manifest.get("schema") != "nursery-ep-associative-commit-v1-output-manifest-v1"
        or manifest.get("credit") is not False
        or manifest.get("exclusions") != exclusions
        or source_rows != actual_rows
        or manifest.get("file_count") != len(actual_rows)
        or manifest.get("covered_bytes") != sum(row["bytes"] for row in actual_rows)
        or manifest.get("result_path") != "result.json"
        or manifest.get("result_sha256") != by_relative["result.json"]["sha256"]
    ):
        raise PublicationError("Nursery EP output manifest differs")
    if completion != {
        "credit": False,
        "output_manifest_sha256": by_relative["output-manifest.json"]["sha256"],
        "result_sha256": by_relative["result.json"]["sha256"],
        "schema": "nursery-ep-associative-commit-v1-complete-v1",
        "terminal_token": token,
    }:
        raise PublicationError("Nursery EP completion chain differs")
    return ProtocolResult(
        output_directory=NURSERY_EP_OUTPUT,
        lease_claim=claim,
        source_manifest=_artifact(worktree, by_relative["output-manifest.json"]["path"]),
        primary_result=_artifact(worktree, by_relative["result.json"]["path"]),
        completion=_artifact(worktree, by_relative["COMPLETE.json"]["path"]),
        corpus_inventory=tuple(inventory),
        corpus_bytes=corpus_bytes,
        max_output_bytes=50_000_000,
        protocol_seals={
            "engineering_authority": dict(dependencies[0]),
            "preregistration": prereg_artifact,
            "protocol_id": NURSERY_EP_PROTOCOL_ID,
        },
    )


PROTOCOL_ADAPTERS[NURSERY_EP_PROTOCOL_ID] = _validate_nursery_ep_v1


def _authenticate_nursery_multiwell_executable_python(
    worktree: Path,
    authority_commit: str,
) -> dict[str, dict[str, Any]]:
    """Bind every local Python module the sealed validator can execute."""

    authenticated: dict[str, dict[str, Any]] = {}
    for relative in NURSERY_MULTIWELL_EXECUTABLE_PYTHON_PATHS:
        authority = _git_blob_artifact(worktree, authority_commit, relative)
        current = _repo_path(worktree, relative, "Multiwell executable source")
        try:
            info = current.stat(follow_symlinks=False)
            raw = current.read_bytes()
        except OSError as exc:
            raise PublicationError(
                f"Multiwell executable source is unavailable: {relative}"
            ) from exc
        if (
            current.is_symlink()
            or not stat.S_ISREG(info.st_mode)
            or len(raw) != authority["bytes"]
            or _sha256_bytes(raw) != authority["sha256"]
        ):
            raise PublicationError(
                f"Multiwell executable source differs from authority: {relative}"
            )
        authenticated[relative] = authority
    return authenticated


def _validate_nursery_multiwell_write_scope(spec: Mapping[str, Any]) -> None:
    work_id = spec.get("work_id")
    if not isinstance(work_id, str) or WORK_ID.fullmatch(work_id) is None:
        raise PublicationError("Multiwell WorkSpec identity is malformed")
    expected = sorted(
        {
            NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT,
            NURSERY_MULTIWELL_APPEND_RECALL_CLAIM,
            f"{RECEIPT_ROOT}/{work_id}",
        }
    )
    scope = spec.get("scope")
    actual = scope.get("write_paths") if isinstance(scope, Mapping) else None
    if actual != expected:
        raise PublicationError(
            "Multiwell effective scientific write scope is not exact"
        )


def _nursery_multiwell_stdout_bytes(
    *, result_bytes: int, result_sha256: str, terminal_token: str
) -> bytes:
    return (
        json.dumps(
            {
                "result_bytes": result_bytes,
                "result_sha256": result_sha256,
                "terminal_token": terminal_token,
            },
            sort_keys=True,
        )
        + "\n"
    ).encode("utf-8")


@contextmanager
def _isolated_nursery_multiwell_validator(worktree: Path) -> Iterator[Any]:
    """Load the validator and its package only from one authority worktree."""

    worktree = worktree.resolve(strict=True)
    validator_relative = (
        "experiments/lm_core/nursery_multiwell_append_recall_v1/"
        "validate_results.py"
    )
    validator_path = _repo_path(
        worktree,
        validator_relative,
        "Multiwell numeric validator",
    )
    worktree_text = str(worktree)
    worktree_resolved = worktree
    previous_path = list(sys.path)
    previous_experiments = {
        name: module
        for name, module in sys.modules.items()
        if name == "experiments" or name.startswith("experiments.")
    }
    validator_name = (
        "foundation_result_publisher_nursery_multiwell_append_recall_validator_"
        f"{_sha256_bytes(str(validator_path).encode())[:12]}"
    )
    missing = object()
    previous_validator = sys.modules.pop(validator_name, missing)

    isolated_tail: list[str] = []
    publisher_relative = Path(
        "experiments/lm_core/command_center/scientific_result_publisher.py"
    )
    for entry in previous_path:
        try:
            resolved = Path(entry or os.getcwd()).resolve()
        except OSError:
            resolved = None
        if resolved == worktree_resolved:
            continue
        if resolved is not None and (resolved / publisher_relative).is_file():
            # Never leave another Foundation checkout available as an import
            # fallback while authority-owned scientific code is executing.
            continue
        isolated_tail.append(entry)

    for name in previous_experiments:
        sys.modules.pop(name, None)
    sys.path[:] = [worktree_text, *isolated_tail]
    namespace = types.ModuleType("experiments")
    namespace.__package__ = "experiments"
    namespace.__path__ = [str(worktree / "experiments")]
    sys.modules["experiments"] = namespace
    importlib.invalidate_caches()

    try:
        try:
            spec = importlib.util.spec_from_file_location(
                validator_name, validator_path
            )
            if spec is None or spec.loader is None:
                raise PublicationError(
                    f"cannot load governed protocol module {validator_path}"
                )
            validator = importlib.util.module_from_spec(spec)
            sys.modules[validator_name] = validator
            spec.loader.exec_module(validator)
            if not sys.path or sys.path[0] != worktree_text:
                raise PublicationError(
                    "Multiwell authority worktree lost import-path precedence"
                )

            package_name = (
                "experiments.lm_core.nursery_multiwell_append_recall_v1"
            )
            loaded = {
                "lm_core package": (
                    sys.modules.get("experiments.lm_core"),
                    "experiments/lm_core/__init__.py",
                ),
                "multiwell package": (
                    sys.modules.get(package_name),
                    f"{package_name.replace('.', '/')}/__init__.py",
                ),
                "multiwell model": (
                    getattr(validator, "model", None),
                    f"{package_name.replace('.', '/')}/model.py",
                ),
                "multiwell runner": (
                    getattr(validator, "runner", None),
                    f"{package_name.replace('.', '/')}/runner.py",
                ),
                "multiwell validator": (validator, validator_relative),
            }
            namespace_paths = [
                Path(row).resolve()
                for row in getattr(sys.modules.get("experiments"), "__path__", ())
            ]
            if namespace_paths != [(worktree / "experiments").resolve()]:
                raise PublicationError(
                    "Multiwell authority import namespace admitted a fallback checkout"
                )
            for label, (module, relative) in loaded.items():
                origin = getattr(module, "__file__", None)
                expected = (worktree / relative).resolve()
                if not isinstance(origin, str) or Path(origin).resolve() != expected:
                    raise PublicationError(
                        f"{label} did not load from the authority worktree"
                    )
            model_name = f"{package_name}.model"
            runner_name = f"{package_name}.runner"
            if (
                getattr(validator, "model", None) is not sys.modules.get(model_name)
                or getattr(validator, "runner", None)
                is not sys.modules.get(runner_name)
            ):
                raise PublicationError(
                    "Multiwell validator dependency identity crossed worktrees"
                )
        except PublicationError:
            raise
        except Exception as exc:
            detail = str(exc).strip() or type(exc).__name__
            raise PublicationError(
                f"cannot load isolated Multiwell validator: {detail}"
            ) from exc
        yield validator
    finally:
        for name in list(sys.modules):
            if name == "experiments" or name.startswith("experiments."):
                sys.modules.pop(name, None)
        sys.modules.update(previous_experiments)
        if previous_validator is missing:
            sys.modules.pop(validator_name, None)
        else:
            sys.modules[validator_name] = previous_validator
        sys.path[:] = previous_path
        importlib.invalidate_caches()


def _validate_nursery_multiwell_numeric_projection(
    worktree: Path,
    result: Mapping[str, Any],
    predicates: Mapping[str, Any],
    token: Any,
    *,
    result_path: Path | None = None,
) -> None:
    """Recompute every compact numeric gate before result publication."""

    try:
        with _isolated_nursery_multiwell_validator(worktree) as validator:
            if result_path is not None:
                validated = validator.validate_result(result_path, governed=True)
                if validated != result:
                    raise PublicationError("validated Multiwell result bytes differ")
            numeric = validator.recompute_evidence(result.get("units"), governed=True)
    except Exception as exc:
        detail = str(exc).strip() or type(exc).__name__
        raise PublicationError(
            f"Multiwell numeric evidence does not recompute: {detail}"
        ) from exc
    if (
        numeric.get("control_valid") is not True
        or numeric.get("predicates") != predicates
        or numeric.get("terminal_token") != token
    ):
        raise PublicationError("Multiwell numeric gates differ from terminal projection")


def _validate_nursery_multiwell_append_recall_v1(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    """Validate the exact four-file shared-carrier multiwell result."""

    del candidate
    _validate_nursery_multiwell_write_scope(spec)
    executable_authority = _authenticate_nursery_multiwell_executable_python(
        worktree, str(receipt.get("authority_commit"))
    )
    dependencies = list(spec.get("dependencies", []))
    if (
        len(dependencies) != 1
        or not isinstance(dependencies[0], Mapping)
        or not isinstance(dependencies[0].get("decision_sha256"), str)
    ):
        raise PublicationError(
            "Multiwell WorkSpec must bind one completed source-bundle Decision"
        )
    expected_argv = [
        "experiments/lm_core/run_exact_python.sh",
        "experiments/lm_core/nursery_multiwell_append_recall_v1/runner.py",
        "--mode",
        "governed",
        "--out-dir",
        NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT,
        "--lease-claim",
        NURSERY_MULTIWELL_APPEND_RECALL_CLAIM,
    ]
    if command.get("argv") != expected_argv or command.get("cwd") != ".":
        raise PublicationError("Multiwell governed command drifted")
    if (
        spec.get("question", {}).get("protocol_evidence_id")
        != NURSERY_MULTIWELL_APPEND_RECALL_PROTOCOL_ID
    ):
        raise PublicationError("Multiwell protocol identity drifted")
    claims = spec.get("claim_ceiling")
    if (
        not isinstance(claims, list)
        or len(claims) != 1
        or not isinstance(claims[0], Mapping)
        or claims[0].get("claim_id")
        != "nursery-multiwell-append-recall-v1-scientific-execution"
        or claims[0].get("max_rung") != 0
    ):
        raise PublicationError("Multiwell scientific claim ceiling drifted")

    prereg_artifact = _git_blob_artifact(
        worktree,
        str(receipt["authority_commit"]),
        NURSERY_MULTIWELL_APPEND_RECALL_PREREG,
    )
    if prereg_artifact["bytes"] > 2 * 1024 * 1024:
        raise PublicationError("Multiwell preregistration exceeds its byte ceiling")
    prereg_path = _repo_path(
        worktree,
        NURSERY_MULTIWELL_APPEND_RECALL_PREREG,
        "Multiwell preregistration",
    )
    prereg = _strict_json_file(
        prereg_path,
        "Multiwell preregistration",
        sealed=False,
    )
    if _sha256_file(prereg_path) != prereg_artifact["sha256"]:
        raise PublicationError(
            "Multiwell preregistration differs from its Git authority blob"
        )
    if (
        prereg.get("schema")
        != "nursery-multiwell-append-recall-v1-scientific-preregistration-v1"
        or prereg.get("experiment_id")
        != NURSERY_MULTIWELL_APPEND_RECALL_EXPERIMENT_ID
        or prereg.get("protocol_evidence_id")
        != NURSERY_MULTIWELL_APPEND_RECALL_PROTOCOL_ID
        or prereg.get("status") != "scientific-preregistered"
        or prereg.get("claim") != claims[0]
        or prereg.get("execution", {}).get("master_seeds")
        != [2026082701, 2026082702, 2026082703, 2026082704]
        or prereg.get("execution", {}).get("rk4_dt") != 0.005
        or prereg.get("execution", {}).get("rk4_dt_source_amendment")
        != {
            "baseline_dt": 0.002,
            "candidate_dt": 0.005,
            "categorical_fields_identical": 468,
            "comparison_duration_seconds": 119.63731583300978,
            "endpoint_delta_tolerance": 0.001,
            "maximum_endpoint_delta": 8.461853440167033e-11,
            "numeric_fields_compared": 132,
            "scenario_count": 8,
            "scientific_seeds_accessed": False,
            "synthetic_master_seed": 990107,
        }
        or prereg.get("execution", {}).get("phase_timeout_seconds") != 480
        or prereg.get("geometry", {}).get("structural_census_sha256")
        != "74e4e06a96f866d0e35ef4b956957b05e18fdd22a307cec423d889fe5cbfa985"
        or prereg.get("storage", {}).get("output_files_exact")
        != NURSERY_MULTIWELL_APPEND_RECALL_MAX_FILES
        or prereg.get("storage", {}).get("output_bytes_max")
        != NURSERY_MULTIWELL_APPEND_RECALL_MAX_BYTES
        or prereg.get("terminal_predicates")
        != [
            "append_retention",
            "cue_withdrawal",
            "direct_return",
            "nonerasure",
            "source_capture",
            "specificity",
            "transverse_margin",
        ]
        or prereg.get("terminal_tokens_in_order")
        != ["INVALID_ASSAY", *NURSERY_MULTIWELL_APPEND_RECALL_TOKENS]
    ):
        raise PublicationError("Multiwell preregistration bindings drifted")

    claim = _artifact(worktree, NURSERY_MULTIWELL_APPEND_RECALL_CLAIM)
    claim_value = _strict_json_file(
        _repo_path(
            worktree,
            NURSERY_MULTIWELL_APPEND_RECALL_CLAIM,
            "Multiwell execution claim",
        ),
        "Multiwell execution claim",
        max_bytes=2 * 1024 * 1024,
    )
    expected_claim = {
        "credit": False,
        "experiment_id": NURSERY_MULTIWELL_APPEND_RECALL_EXPERIMENT_ID,
        "output_directory": NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT,
        "preregistration_sha256": prereg_artifact["sha256"],
        "protocol_evidence_id": NURSERY_MULTIWELL_APPEND_RECALL_PROTOCOL_ID,
        "schema": "nursery-multiwell-append-recall-v1-execution-claim-v1",
        "work_id": spec.get("work_id"),
        "work_spec_sha256": spec.get("object_sha256"),
    }
    if claim_value != expected_claim:
        raise PublicationError("Multiwell execution claim differs")

    output = _repo_path(
        worktree,
        NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT,
        "Multiwell output",
    )
    inventory = _inventory_tree(
        output,
        NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT,
        allowed_directories=set(),
    )
    expected_paths = {
        "result.json",
        "EXPERIMENT_JOURNAL.md",
        "output-manifest.json",
        "COMPLETE.json",
    }
    if {row["relative_path"] for row in inventory} != expected_paths:
        raise PublicationError("Multiwell corpus path census drifted")
    corpus_bytes = sum(row["bytes"] for row in inventory)
    if (
        len(inventory) != NURSERY_MULTIWELL_APPEND_RECALL_MAX_FILES
        or corpus_bytes > NURSERY_MULTIWELL_APPEND_RECALL_MAX_BYTES
    ):
        raise PublicationError("Multiwell corpus exceeds its frozen ceiling")
    by_relative = {row["relative_path"]: row for row in inventory}
    result_path = output / "result.json"
    manifest_path = output / "output-manifest.json"
    completion_path = output / "COMPLETE.json"
    result = _strict_json_file(
        result_path, "Multiwell result", max_bytes=NURSERY_MULTIWELL_APPEND_RECALL_MAX_BYTES
    )
    manifest = _strict_json_file(
        manifest_path,
        "Multiwell output manifest",
        max_bytes=NURSERY_MULTIWELL_APPEND_RECALL_MAX_BYTES,
    )
    completion = _strict_json_file(
        completion_path, "Multiwell completion", max_bytes=2 * 1024 * 1024
    )
    for path, value, label in (
        (result_path, result, "result"),
        (manifest_path, manifest, "output manifest"),
        (completion_path, completion, "completion"),
    ):
        if path.read_bytes() != _stable_bytes(value):
            raise PublicationError(f"Multiwell {label} is not stable JSON")

    token = result.get("terminal_token")
    units = result.get("units")
    if (
        not isinstance(units, list)
        or len(units) != 4
        or any(not isinstance(unit, dict) for unit in units)
        or [unit.get("seed") for unit in units]
        != prereg["execution"]["master_seeds"]
    ):
        raise PublicationError("Multiwell unit seed census drifted")
    predicates = result.get("summary", {}).get("predicates")
    predicate_keys = {
        "append_retention",
        "cue_withdrawal",
        "direct_return",
        "nonerasure",
        "source_capture",
        "specificity",
        "transverse_margin",
    }
    if not isinstance(predicates, dict) or set(predicates) != predicate_keys:
        raise PublicationError("Multiwell predicate set drifted")
    if any(type(value) is not bool for value in predicates.values()):
        raise PublicationError("Multiwell predicates are not exact booleans")
    expected_stdout = _nursery_multiwell_stdout_bytes(
        result_bytes=by_relative["result.json"]["bytes"],
        result_sha256=by_relative["result.json"]["sha256"],
        terminal_token=str(token),
    )
    stdout_receipt = receipt.get("stdout")
    if (
        not isinstance(stdout_receipt, Mapping)
        or stdout_receipt.get("bytes") != len(expected_stdout)
        or stdout_receipt.get("sha256") != _sha256_bytes(expected_stdout)
    ):
        raise PublicationError(
            "Multiwell execution stdout is not bound to the terminal result"
        )
    _validate_nursery_multiwell_numeric_projection(
        worktree, result, predicates, token, result_path=result_path
    )
    expected_token = NURSERY_MULTIWELL_APPEND_RECALL_POSITIVE
    for key, failure in (
        ("nonerasure", "MULTIWELL_NONERASURE_FAILURE"),
        ("transverse_margin", "STATIONARY_WITHOUT_TRANSVERSE_MARGIN"),
        ("direct_return", "SUPPORTED_TRANSVERSE_MODES_NO_DIRECT_RETURN"),
        ("source_capture", "SUPPORTED_LOCAL_FIVE_MODE_CARRIER_NO_SOURCE_CAPTURE"),
        ("cue_withdrawal", "SUPPORTED_SOURCE_CAPTURE_NO_CUE_WITHDRAWAL"),
        ("append_retention", "SUPPORTED_CUE_RECALL_NOT_APPEND_RETAINED"),
        ("specificity", "SUPPORTED_FIVE_MODE_APPEND_RECALL_UNSPECIFIC"),
    ):
        if not predicates[key]:
            expected_token = failure
            break
    prereg_receipt = result.get("custody", {}).get("preregistration")
    expected_prereg_receipt = _artifact_without_media(prereg_artifact)
    if (
        result.get("schema") != "nursery-multiwell-append-recall-v1-result-v1"
        or result.get("experiment_id")
        != NURSERY_MULTIWELL_APPEND_RECALL_EXPERIMENT_ID
        or result.get("governed") is not True
        or result.get("status") != "scientific_execution_complete"
        or result.get("scientific_credit") is not False
        or result.get("claim_ceiling") != prereg.get("claim_ceiling")
        or token not in NURSERY_MULTIWELL_APPEND_RECALL_TOKENS
        or token != expected_token
        or result.get("summary", {}).get("passed")
        is not (token == NURSERY_MULTIWELL_APPEND_RECALL_POSITIVE)
        or result.get("configuration", {}).get("seeds")
        != prereg["execution"]["master_seeds"]
        or result.get("configuration", {}).get("rk4_dt")
        != prereg["execution"]["rk4_dt"]
        or result.get("configuration", {}).get("direct_duration")
        != prereg["execution"]["direct_duration"]
        or result.get("configuration", {}).get("cue_duration")
        != prereg["execution"]["cue_duration"]
        or result.get("configuration", {}).get("withdrawal_duration")
        != prereg["execution"]["withdrawal_duration"]
        or result.get("configuration", {}).get("replicates")
        != prereg["execution"]["direct_replicates"]
        or prereg_receipt != expected_prereg_receipt
        or result.get("custody", {}).get("work_id") != spec.get("work_id")
        or result.get("custody", {}).get("work_spec_sha256")
        != spec.get("object_sha256")
    ):
        raise PublicationError("Multiwell terminal result envelope drifted")

    exclusions = ["output-manifest.json", "COMPLETE.json"]
    actual_rows = [
        {"bytes": row["bytes"], "path": row["relative_path"], "sha256": row["sha256"]}
        for row in inventory
        if row["relative_path"] not in exclusions
    ]
    if (
        manifest.get("schema")
        != "nursery-multiwell-append-recall-v1-output-manifest-v1"
        or manifest.get("credit") is not False
        or manifest.get("exclusions") != exclusions
        or manifest.get("files") != actual_rows
        or manifest.get("file_count") != len(actual_rows)
        or manifest.get("covered_bytes")
        != sum(row["bytes"] for row in actual_rows)
        or manifest.get("result_path") != "result.json"
        or manifest.get("result_sha256") != by_relative["result.json"]["sha256"]
    ):
        raise PublicationError("Multiwell output manifest differs")
    expected_completion = {
        "credit": False,
        "output_manifest_sha256": by_relative["output-manifest.json"]["sha256"],
        "result_sha256": by_relative["result.json"]["sha256"],
        "schema": "nursery-multiwell-append-recall-v1-complete-v1",
        "terminal_token": token,
    }
    if completion != expected_completion:
        raise PublicationError("Multiwell completion chain differs")
    return ProtocolResult(
        output_directory=NURSERY_MULTIWELL_APPEND_RECALL_OUTPUT,
        lease_claim=claim,
        source_manifest=_artifact(worktree, by_relative["output-manifest.json"]["path"]),
        primary_result=_artifact(worktree, by_relative["result.json"]["path"]),
        completion=_artifact(worktree, by_relative["COMPLETE.json"]["path"]),
        corpus_inventory=tuple(inventory),
        corpus_bytes=corpus_bytes,
        max_output_bytes=NURSERY_MULTIWELL_APPEND_RECALL_MAX_BYTES,
        protocol_seals={
            "engineering_authority": dict(dependencies[0]),
            "executable_python_authority": executable_authority,
            "execution_stdout": {
                "bytes": len(expected_stdout),
                "sha256": _sha256_bytes(expected_stdout),
            },
            "preregistration": prereg_artifact,
            "protocol_id": NURSERY_MULTIWELL_APPEND_RECALL_PROTOCOL_ID,
        },
    )


PROTOCOL_ADAPTERS[NURSERY_MULTIWELL_APPEND_RECALL_PROTOCOL_ID] = (
    _validate_nursery_multiwell_append_recall_v1
)


def _load_authenticated_nursery_multiwell_v2_numpy() -> Any:
    """Load NumPy only from Foundation's exact isolated research runtime."""

    global _AUTHENTICATED_NURSERY_MULTIWELL_V2_NUMPY

    publisher_root = Path(__file__).resolve(strict=True).parents[3]
    runtime_root = (
        _git_common_directory(publisher_root)
        / "foundation-coordination-v1/research-runtime-v1/toolchains/cpython-3.12.11"
    )
    expected_python = runtime_root / "bin/python3.12"
    expected_site = runtime_root / "lib/python3.12/site-packages"
    try:
        python_info = expected_python.stat(follow_symlinks=False)
        actual_python = Path(sys.executable).resolve(strict=True)
    except OSError as exc:
        raise PublicationError(
            "Multiwell V2 publisher exact research Python is unavailable; "
            "launch researchctl through experiments/lm_core/run_exact_python.sh"
        ) from exc
    if (
        expected_python.is_symlink()
        or not stat.S_ISREG(python_info.st_mode)
        or python_info.st_nlink != 1
        or python_info.st_mode & 0o111 == 0
        or actual_python != expected_python.resolve(strict=True)
        or sys.version_info[:3] != NURSERY_MULTIWELL_V2_PYTHON_VERSION
        or sys.flags.isolated != 1
        or sys.flags.no_user_site != 1
        or not sys.dont_write_bytecode
        or _sha256_file(expected_python) != NURSERY_MULTIWELL_V2_PYTHON_SHA256
    ):
        raise PublicationError(
            "Multiwell V2 publisher requires exact isolated CPython 3.12.11; "
            "launch researchctl through experiments/lm_core/run_exact_python.sh"
        )

    numpy_module = _AUTHENTICATED_NURSERY_MULTIWELL_V2_NUMPY
    if numpy_module is None:
        preloaded = sorted(
            name
            for name in sys.modules
            if name == "numpy" or name.startswith("numpy.")
        )
        if preloaded:
            numpy_module = sys.modules.get("numpy")
            if numpy_module is None:
                raise PublicationError(
                    "Multiwell V2 NumPy namespace is only partially loaded"
                )
        else:
            previous_path = list(sys.path)
            runtime_import_path = [
                runtime_root / "lib/python312.zip",
                runtime_root / "lib/python3.12",
                runtime_root / "lib/python3.12/lib-dynload",
                expected_site,
            ]
            try:
                sys.path[:] = [str(path) for path in runtime_import_path]
                importlib.invalidate_caches()
                numpy_module = importlib.import_module("numpy")
            except Exception as exc:
                for name in list(sys.modules):
                    if name == "numpy" or name.startswith("numpy."):
                        sys.modules.pop(name, None)
                detail = str(exc).strip() or type(exc).__name__
                raise PublicationError(
                    f"cannot load NumPy from exact Multiwell V2 runtime: {detail}"
                ) from exc
            finally:
                sys.path[:] = previous_path
                importlib.invalidate_caches()

    if sys.modules.get("numpy") is not numpy_module:
        raise PublicationError("Multiwell V2 authenticated NumPy identity changed")
    origin = getattr(numpy_module, "__file__", None)
    try:
        expected_init = (expected_site / "numpy/__init__.py").resolve(strict=True)
        resolved_numpy_origin = (
            Path(origin).resolve(strict=True) if isinstance(origin, str) else None
        )
    except OSError as exc:
        raise PublicationError(
            "Multiwell V2 NumPy identity differs from exact runtime"
        ) from exc
    if (
        getattr(numpy_module, "__version__", None)
        != NURSERY_MULTIWELL_V2_NUMPY_VERSION
        or resolved_numpy_origin != expected_init
    ):
        raise PublicationError("Multiwell V2 NumPy identity differs from exact runtime")
    numpy_root = expected_init.parent
    for name, module in sys.modules.items():
        if name != "numpy" and not name.startswith("numpy."):
            continue
        module_origin = getattr(module, "__file__", None)
        try:
            resolved_origin = (
                Path(module_origin).resolve(strict=True)
                if isinstance(module_origin, str)
                else None
            )
        except OSError as exc:
            raise PublicationError(
                f"Multiwell V2 NumPy module origin is unavailable: {name}"
            ) from exc
        namespace_paths = []
        if resolved_origin is None:
            try:
                namespace_paths = [
                    Path(path).resolve(strict=True)
                    for path in getattr(module, "__path__", ())
                ]
            except OSError as exc:
                raise PublicationError(
                    f"Multiwell V2 NumPy namespace is unavailable: {name}"
                ) from exc
        origin_inside = resolved_origin is not None and (
            resolved_origin == numpy_root or numpy_root in resolved_origin.parents
        )
        namespace_inside = bool(namespace_paths) and all(
            path == numpy_root or numpy_root in path.parents
            for path in namespace_paths
        )
        if not origin_inside and not namespace_inside:
            raise PublicationError(
                f"Multiwell V2 NumPy module escaped exact runtime: {name}"
            )
    _AUTHENTICATED_NURSERY_MULTIWELL_V2_NUMPY = numpy_module
    return numpy_module


def _authenticate_nursery_multiwell_v2_executable_python(
    worktree: Path,
    authority_commit: str,
) -> dict[str, dict[str, Any]]:
    """Bind every V2 module that the isolated result validator can execute."""

    authenticated: dict[str, dict[str, Any]] = {}
    for relative in NURSERY_MULTIWELL_V2_EXECUTABLE_PYTHON_PATHS:
        authority = _git_blob_artifact(worktree, authority_commit, relative)
        current = _repo_path(worktree, relative, "Multiwell V2 executable source")
        try:
            info = current.stat(follow_symlinks=False)
            raw = current.read_bytes()
        except OSError as exc:
            raise PublicationError(
                f"Multiwell V2 executable source is unavailable: {relative}"
            ) from exc
        if (
            current.is_symlink()
            or not stat.S_ISREG(info.st_mode)
            or len(raw) != authority["bytes"]
            or _sha256_bytes(raw) != authority["sha256"]
        ):
            raise PublicationError(
                f"Multiwell V2 executable source differs from authority: {relative}"
            )
        authenticated[relative] = authority
    return authenticated


def _validate_nursery_multiwell_v2_write_scope(spec: Mapping[str, Any]) -> None:
    work_id = spec.get("work_id")
    if not isinstance(work_id, str) or WORK_ID.fullmatch(work_id) is None:
        raise PublicationError("Multiwell V2 WorkSpec identity is malformed")
    expected = sorted(
        {
            NURSERY_MULTIWELL_V2_OUTPUT,
            NURSERY_MULTIWELL_V2_CLAIM,
            f"{RECEIPT_ROOT}/{work_id}",
        }
    )
    scope = spec.get("scope")
    actual = scope.get("write_paths") if isinstance(scope, Mapping) else None
    if actual != expected:
        raise PublicationError(
            "Multiwell V2 effective scientific write scope is not exact"
        )


@contextmanager
def _isolated_nursery_multiwell_v2_validator(worktree: Path) -> Iterator[Any]:
    """Load only the authenticated V2 package from one authority checkout."""

    authenticated_numpy = _load_authenticated_nursery_multiwell_v2_numpy()
    worktree = worktree.resolve(strict=True)
    validator_relative = (
        "experiments/lm_core/nursery_multiwell_append_recall_v2/"
        "validate_results.py"
    )
    validator_path = _repo_path(
        worktree,
        validator_relative,
        "Multiwell V2 numeric validator",
    )
    worktree_text = str(worktree)
    previous_path = list(sys.path)
    previous_experiments = {
        name: module
        for name, module in sys.modules.items()
        if name == "experiments" or name.startswith("experiments.")
    }
    validator_name = (
        "foundation_result_publisher_nursery_multiwell_v2_validator_"
        f"{_sha256_bytes(str(validator_path).encode())[:12]}"
    )
    missing = object()
    previous_validator = sys.modules.pop(validator_name, missing)

    isolated_tail: list[str] = []
    publisher_relative = Path(
        "experiments/lm_core/command_center/scientific_result_publisher.py"
    )
    for entry in previous_path:
        try:
            resolved = Path(entry or os.getcwd()).resolve()
        except OSError:
            resolved = None
        if resolved == worktree:
            continue
        if resolved is not None and (resolved / publisher_relative).is_file():
            continue
        isolated_tail.append(entry)

    for name in previous_experiments:
        sys.modules.pop(name, None)
    sys.path[:] = [worktree_text, *isolated_tail]
    namespace = types.ModuleType("experiments")
    namespace.__package__ = "experiments"
    namespace.__path__ = [str(worktree / "experiments")]
    sys.modules["experiments"] = namespace
    importlib.invalidate_caches()

    try:
        try:
            spec = importlib.util.spec_from_file_location(
                validator_name, validator_path
            )
            if spec is None or spec.loader is None:
                raise PublicationError(
                    f"cannot load governed protocol module {validator_path}"
                )
            validator = importlib.util.module_from_spec(spec)
            sys.modules[validator_name] = validator
            spec.loader.exec_module(validator)
            if not sys.path or sys.path[0] != worktree_text:
                raise PublicationError(
                    "Multiwell V2 authority worktree lost import-path precedence"
                )

            package_name = "experiments.lm_core.nursery_multiwell_append_recall_v2"
            loaded = {
                "lm_core package": (
                    sys.modules.get("experiments.lm_core"),
                    "experiments/lm_core/__init__.py",
                ),
                "multiwell V2 package": (
                    sys.modules.get(package_name),
                    f"{package_name.replace('.', '/')}/__init__.py",
                ),
                "multiwell V2 model": (
                    getattr(validator, "model", None),
                    f"{package_name.replace('.', '/')}/model.py",
                ),
                "multiwell V2 runner": (
                    getattr(validator, "runner", None),
                    f"{package_name.replace('.', '/')}/runner.py",
                ),
                "multiwell V2 validator": (validator, validator_relative),
            }
            namespace_paths = [
                Path(row).resolve()
                for row in getattr(sys.modules.get("experiments"), "__path__", ())
            ]
            if namespace_paths != [(worktree / "experiments").resolve()]:
                raise PublicationError(
                    "Multiwell V2 authority import namespace admitted a fallback checkout"
                )
            for label, (module, relative) in loaded.items():
                origin = getattr(module, "__file__", None)
                expected = (worktree / relative).resolve()
                if not isinstance(origin, str) or Path(origin).resolve() != expected:
                    raise PublicationError(
                        f"{label} did not load from the authority worktree"
                    )
            model_name = f"{package_name}.model"
            runner_name = f"{package_name}.runner"
            if (
                getattr(validator, "model", None) is not sys.modules.get(model_name)
                or getattr(validator, "runner", None) is not sys.modules.get(runner_name)
            ):
                raise PublicationError(
                    "Multiwell V2 validator dependency identity crossed worktrees"
                )
            if any(
                getattr(module, "np", None) is not authenticated_numpy
                for module in (
                    validator,
                    getattr(validator, "model", None),
                    getattr(validator, "runner", None),
                )
            ):
                raise PublicationError(
                    "Multiwell V2 validator did not retain authenticated NumPy"
                )
        except PublicationError:
            raise
        except Exception as exc:
            detail = str(exc).strip() or type(exc).__name__
            raise PublicationError(
                f"cannot load isolated Multiwell V2 validator: {detail}"
            ) from exc
        yield validator
    finally:
        for name in list(sys.modules):
            if name == "experiments" or name.startswith("experiments."):
                sys.modules.pop(name, None)
        sys.modules.update(previous_experiments)
        if previous_validator is missing:
            sys.modules.pop(validator_name, None)
        else:
            sys.modules[validator_name] = previous_validator
        sys.path[:] = previous_path
        importlib.invalidate_caches()


def _validate_nursery_multiwell_v2_numeric_projection(
    worktree: Path,
    result: Mapping[str, Any],
    predicates: Mapping[str, Any],
    token: Any,
    *,
    result_path: Path | None = None,
) -> None:
    """Recompute every V2 numeric gate and persisted hard-control diagnostic."""

    try:
        with _isolated_nursery_multiwell_v2_validator(worktree) as validator:
            if result_path is not None:
                validated = validator.validate_result(result_path, governed=True)
                if validated != result:
                    raise PublicationError("validated Multiwell V2 result bytes differ")
            numeric = validator.recompute_evidence(result.get("units"), governed=True)
    except Exception as exc:
        detail = str(exc).strip() or type(exc).__name__
        raise PublicationError(
            f"Multiwell V2 numeric evidence does not recompute: {detail}"
        ) from exc
    diagnostics = numeric.get("hard_control_diagnostics")
    if (
        not isinstance(diagnostics, Mapping)
        or diagnostics.get("evaluated") is not True
        or any(
            type(diagnostics.get(key)) is not bool
            for key in (
                "both_failed",
                "overwrite_passed",
                "scramble_full_stack_passed",
                "scramble_passed",
            )
        )
        or numeric.get("predicates") != predicates
        or numeric.get("terminal_token") != token
    ):
        raise PublicationError(
            "Multiwell V2 numeric or hard-control gates differ from terminal projection"
        )


def _validate_nursery_multiwell_append_recall_v2(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    """Validate the exact four-file V2 observability-repair result."""

    del candidate
    _validate_nursery_multiwell_v2_write_scope(spec)
    executable_authority = _authenticate_nursery_multiwell_v2_executable_python(
        worktree, str(receipt.get("authority_commit"))
    )
    dependencies = list(spec.get("dependencies", []))
    if (
        len(dependencies) != 1
        or not isinstance(dependencies[0], Mapping)
        or not isinstance(dependencies[0].get("decision_sha256"), str)
    ):
        raise PublicationError(
            "Multiwell V2 WorkSpec must bind one completed source-bundle Decision"
        )
    expected_argv = [
        "experiments/lm_core/run_exact_python.sh",
        "experiments/lm_core/nursery_multiwell_append_recall_v2/runner.py",
        "--mode",
        "governed",
        "--out-dir",
        NURSERY_MULTIWELL_V2_OUTPUT,
        "--lease-claim",
        NURSERY_MULTIWELL_V2_CLAIM,
    ]
    if (
        command.get("command_id") != NURSERY_MULTIWELL_V2_COMMAND_ID
        or command.get("argv") != expected_argv
        or command.get("cwd") != "."
        or receipt.get("command_id") != NURSERY_MULTIWELL_V2_COMMAND_ID
    ):
        raise PublicationError("Multiwell V2 governed command identity drifted")
    if (
        spec.get("question", {}).get("protocol_evidence_id")
        != NURSERY_MULTIWELL_V2_PROTOCOL_ID
    ):
        raise PublicationError("Multiwell V2 protocol identity drifted")
    claims = spec.get("claim_ceiling")
    if (
        not isinstance(claims, list)
        or len(claims) != 1
        or not isinstance(claims[0], Mapping)
        or claims[0].get("claim_id")
        != "nursery-multiwell-append-recall-v2-scientific-execution"
        or claims[0].get("max_rung") != 0
    ):
        raise PublicationError("Multiwell V2 scientific claim ceiling drifted")

    prereg_artifact = _git_blob_artifact(
        worktree,
        str(receipt["authority_commit"]),
        NURSERY_MULTIWELL_V2_PREREG,
    )
    prereg_path = _repo_path(
        worktree, NURSERY_MULTIWELL_V2_PREREG, "Multiwell V2 preregistration"
    )
    prereg = _strict_json_file(
        prereg_path,
        "Multiwell V2 preregistration",
        max_bytes=2 * 1024 * 1024,
        sealed=False,
    )
    mechanics_custody = {
        "candidate_dt": 0.005,
        "mechanics_changed": False,
        "predecessor_protocol": NURSERY_MULTIWELL_APPEND_RECALL_PROTOCOL_ID,
        "scientific_seeds_accessed": False,
        "v2_long_dynamics_executed": False,
        "v2_synthetic_test_seed": 990207,
    }
    if (
        _sha256_file(prereg_path) != prereg_artifact["sha256"]
        or prereg.get("schema")
        != "nursery-multiwell-append-recall-v2-scientific-preregistration-v1"
        or prereg.get("experiment_id") != NURSERY_MULTIWELL_V2_EXPERIMENT_ID
        or prereg.get("protocol_evidence_id") != NURSERY_MULTIWELL_V2_PROTOCOL_ID
        or prereg.get("status") != "scientific-preregistered"
        or prereg.get("claim") != claims[0]
        or prereg.get("execution", {}).get("master_seeds")
        != [2026082801, 2026082802, 2026082803, 2026082804]
        or prereg.get("execution", {}).get("command_id")
        != NURSERY_MULTIWELL_V2_COMMAND_ID
        or prereg.get("execution", {}).get("synthetic_test_seed") != 990207
        or prereg.get("execution", {}).get("rk4_dt") != 0.005
        or prereg.get("execution", {}).get("rk4_dt_mechanics_custody")
        != mechanics_custody
        or prereg.get("execution", {}).get("phase_timeout_seconds") != 480
        or prereg.get("geometry", {}).get("structural_census_sha256")
        != "74e4e06a96f866d0e35ef4b956957b05e18fdd22a307cec423d889fe5cbfa985"
        or prereg.get("storage", {}).get("output_files_exact")
        != NURSERY_MULTIWELL_V2_MAX_FILES
        or prereg.get("storage", {}).get("output_bytes_max")
        != NURSERY_MULTIWELL_V2_MAX_BYTES
        or prereg.get("terminal_tokens_in_order")
        != list(NURSERY_MULTIWELL_V2_TOKENS)
    ):
        raise PublicationError("Multiwell V2 preregistration bindings drifted")

    claim = _artifact(worktree, NURSERY_MULTIWELL_V2_CLAIM)
    claim_value = _strict_json_file(
        _repo_path(
            worktree, NURSERY_MULTIWELL_V2_CLAIM, "Multiwell V2 execution claim"
        ),
        "Multiwell V2 execution claim",
        max_bytes=2 * 1024 * 1024,
    )
    expected_claim = {
        "credit": False,
        "experiment_id": NURSERY_MULTIWELL_V2_EXPERIMENT_ID,
        "output_directory": NURSERY_MULTIWELL_V2_OUTPUT,
        "preregistration_sha256": prereg_artifact["sha256"],
        "protocol_evidence_id": NURSERY_MULTIWELL_V2_PROTOCOL_ID,
        "schema": "nursery-multiwell-append-recall-v2-execution-claim-v1",
        "work_id": spec.get("work_id"),
        "work_spec_sha256": spec.get("object_sha256"),
    }
    if claim_value != expected_claim:
        raise PublicationError("Multiwell V2 execution claim differs")

    output = _repo_path(
        worktree, NURSERY_MULTIWELL_V2_OUTPUT, "Multiwell V2 output"
    )
    inventory = _inventory_tree(
        output, NURSERY_MULTIWELL_V2_OUTPUT, allowed_directories=set()
    )
    expected_paths = {
        "result.json",
        "EXPERIMENT_JOURNAL.md",
        "output-manifest.json",
        "COMPLETE.json",
    }
    corpus_bytes = sum(row["bytes"] for row in inventory)
    if (
        {row["relative_path"] for row in inventory} != expected_paths
        or len(inventory) != NURSERY_MULTIWELL_V2_MAX_FILES
        or corpus_bytes > NURSERY_MULTIWELL_V2_MAX_BYTES
    ):
        raise PublicationError("Multiwell V2 corpus path or byte census drifted")
    by_relative = {row["relative_path"]: row for row in inventory}
    result_path = output / "result.json"
    result = _strict_json_file(
        result_path,
        "Multiwell V2 result",
        max_bytes=NURSERY_MULTIWELL_V2_MAX_BYTES,
    )
    manifest = _strict_json_file(
        output / "output-manifest.json",
        "Multiwell V2 output manifest",
        max_bytes=NURSERY_MULTIWELL_V2_MAX_BYTES,
    )
    completion = _strict_json_file(
        output / "COMPLETE.json",
        "Multiwell V2 completion",
        max_bytes=2 * 1024 * 1024,
    )
    token = result.get("terminal_token")
    units = result.get("units")
    predicates = result.get("summary", {}).get("predicates")
    predicate_keys = {
        "append_retention",
        "cue_withdrawal",
        "direct_return",
        "nonerasure",
        "source_capture",
        "specificity",
        "transverse_margin",
    }
    if (
        token not in NURSERY_MULTIWELL_V2_TOKENS
        or not isinstance(units, list)
        or len(units) != 4
        or any(not isinstance(unit, dict) for unit in units)
        or [unit.get("seed") for unit in units]
        != prereg["execution"]["master_seeds"]
        or not isinstance(predicates, dict)
        or set(predicates) != predicate_keys
        or any(type(value) is not bool for value in predicates.values())
    ):
        raise PublicationError("Multiwell V2 terminal vocabulary drifted")
    expected_stdout = _nursery_multiwell_stdout_bytes(
        result_bytes=by_relative["result.json"]["bytes"],
        result_sha256=by_relative["result.json"]["sha256"],
        terminal_token=str(token),
    )
    stdout_receipt = receipt.get("stdout")
    if (
        not isinstance(stdout_receipt, Mapping)
        or stdout_receipt.get("bytes") != len(expected_stdout)
        or stdout_receipt.get("sha256") != _sha256_bytes(expected_stdout)
    ):
        raise PublicationError(
            "Multiwell V2 execution stdout is not bound to the terminal result"
        )
    _validate_nursery_multiwell_v2_numeric_projection(
        worktree, result, predicates, token, result_path=result_path
    )
    exclusions = ["output-manifest.json", "COMPLETE.json"]
    covered = [
        {
            "bytes": row["bytes"],
            "path": row["relative_path"],
            "sha256": row["sha256"],
        }
        for row in inventory
        if row["relative_path"] not in exclusions
    ]
    expected_manifest = {
        "covered_bytes": sum(row["bytes"] for row in covered),
        "credit": False,
        "exclusions": exclusions,
        "file_count": len(covered),
        "files": covered,
        "result_path": "result.json",
        "result_sha256": by_relative["result.json"]["sha256"],
        "schema": "nursery-multiwell-append-recall-v2-output-manifest-v1",
    }
    expected_completion = {
        "credit": False,
        "output_manifest_sha256": by_relative["output-manifest.json"]["sha256"],
        "result_sha256": by_relative["result.json"]["sha256"],
        "schema": "nursery-multiwell-append-recall-v2-complete-v1",
        "terminal_token": token,
    }
    if (
        manifest != expected_manifest
        or completion != expected_completion
        or result.get("schema")
        != "nursery-multiwell-append-recall-v2-result-v1"
        or result.get("experiment_id") != NURSERY_MULTIWELL_V2_EXPERIMENT_ID
        or result.get("governed") is not True
        or result.get("scientific_credit") is not False
        or result.get("status") != "scientific_execution_complete"
        or result.get("claim_ceiling") != prereg.get("claim_ceiling")
        or result.get("configuration", {}).get("seeds")
        != prereg["execution"]["master_seeds"]
        or result.get("configuration", {}).get("rk4_dt")
        != prereg["execution"]["rk4_dt"]
        or result.get("configuration", {}).get("direct_duration")
        != prereg["execution"]["direct_duration"]
        or result.get("configuration", {}).get("cue_duration")
        != prereg["execution"]["cue_duration"]
        or result.get("configuration", {}).get("withdrawal_duration")
        != prereg["execution"]["withdrawal_duration"]
        or result.get("configuration", {}).get("replicates")
        != prereg["execution"]["direct_replicates"]
        or result.get("custody", {}).get("preregistration")
        != _artifact_without_media(prereg_artifact)
        or result.get("summary", {}).get("passed")
        is not (token == NURSERY_MULTIWELL_V2_POSITIVE)
        or result.get("custody", {}).get("work_id") != spec.get("work_id")
        or result.get("custody", {}).get("work_spec_sha256")
        != spec.get("object_sha256")
    ):
        raise PublicationError("Multiwell V2 terminal result envelope drifted")
    return ProtocolResult(
        output_directory=NURSERY_MULTIWELL_V2_OUTPUT,
        lease_claim=claim,
        source_manifest=_artifact(
            worktree, by_relative["output-manifest.json"]["path"]
        ),
        primary_result=_artifact(worktree, by_relative["result.json"]["path"]),
        completion=_artifact(worktree, by_relative["COMPLETE.json"]["path"]),
        corpus_inventory=tuple(inventory),
        corpus_bytes=corpus_bytes,
        max_output_bytes=NURSERY_MULTIWELL_V2_MAX_BYTES,
        protocol_seals={
            "engineering_authority": dict(dependencies[0]),
            "executable_python_authority": executable_authority,
            "execution_stdout": {
                "bytes": len(expected_stdout),
                "sha256": _sha256_bytes(expected_stdout),
            },
            "preregistration": prereg_artifact,
            "protocol_id": NURSERY_MULTIWELL_V2_PROTOCOL_ID,
        },
    )


PROTOCOL_ADAPTERS[NURSERY_MULTIWELL_V2_PROTOCOL_ID] = (
    _validate_nursery_multiwell_append_recall_v2
)


@contextmanager
def _use_nursery_cue_association_binding(
    binding: _CueAssociationPublisherBinding,
) -> Iterator[None]:
    """Bind one reviewed cue protocol while retaining one validator body."""

    replacements = {
        "NURSERY_CUE_ASSOCIATION_PROTOCOL_ID": binding.protocol_id,
        "NURSERY_CUE_ASSOCIATION_EXPERIMENT_ID": binding.experiment_id,
        "NURSERY_CUE_ASSOCIATION_COMMAND_ID": binding.command_id,
        "NURSERY_CUE_ASSOCIATION_PREREG": binding.prereg,
        "NURSERY_CUE_ASSOCIATION_OUTPUT": binding.output,
        "NURSERY_CUE_ASSOCIATION_CLAIM": binding.claim,
        "NURSERY_CUE_ASSOCIATION_PACKAGE": binding.package,
        "NURSERY_CUE_ASSOCIATION_BASE_PACKAGE": binding.base_package,
        "NURSERY_CUE_ASSOCIATION_BASE_MODEL_ATTRIBUTE": binding.base_model_attribute,
        "NURSERY_CUE_ASSOCIATION_PREREG_STATUS": binding.prereg_status,
        "NURSERY_CUE_ASSOCIATION_RUNNER": binding.runner,
        "NURSERY_CUE_ASSOCIATION_VALIDATOR": binding.validator,
        "NURSERY_CUE_ASSOCIATION_EXECUTABLE_PYTHON_PATHS": (
            binding.executable_python_paths
        ),
        "NURSERY_CUE_ASSOCIATION_CLAIM_ID": binding.claim_id,
        "NURSERY_CUE_ASSOCIATION_PREREG_SCHEMA": binding.prereg_schema,
        "NURSERY_CUE_ASSOCIATION_CLAIM_SCHEMA": binding.claim_schema,
        "NURSERY_CUE_ASSOCIATION_RESULT_SCHEMA": binding.result_schema,
        "NURSERY_CUE_ASSOCIATION_COMPLETE_SCHEMA": binding.complete_schema,
        "NURSERY_CUE_ASSOCIATION_REQUIRED_DEPENDENCIES": (
            binding.required_dependencies
        ),
    }
    with _NURSERY_CUE_ASSOCIATION_BINDING_LOCK:
        previous = {name: globals()[name] for name in replacements}
        globals().update(replacements)
        try:
            yield
        finally:
            globals().update(previous)


def _authenticate_nursery_cue_association_executable_python(
    worktree: Path,
    authority_commit: str,
) -> dict[str, dict[str, Any]]:
    """Bind every cue-association module executed by its isolated validator."""

    authenticated: dict[str, dict[str, Any]] = {}
    for relative in NURSERY_CUE_ASSOCIATION_EXECUTABLE_PYTHON_PATHS:
        authority = _git_blob_artifact(worktree, authority_commit, relative)
        current = _repo_path(
            worktree,
            relative,
            "Cue-association executable source",
        )
        try:
            info = current.stat(follow_symlinks=False)
            raw = current.read_bytes()
        except OSError as exc:
            raise PublicationError(
                f"Cue-association executable source is unavailable: {relative}"
            ) from exc
        if (
            current.is_symlink()
            or not stat.S_ISREG(info.st_mode)
            or len(raw) != authority["bytes"]
            or _sha256_bytes(raw) != authority["sha256"]
        ):
            raise PublicationError(
                f"Cue-association executable source differs from authority: {relative}"
            )
        authenticated[relative] = authority
    return authenticated


def _validate_nursery_cue_association_write_scope(
    spec: Mapping[str, Any],
) -> None:
    work_id = spec.get("work_id")
    if not isinstance(work_id, str) or WORK_ID.fullmatch(work_id) is None:
        raise PublicationError("Cue-association WorkSpec identity is malformed")
    expected = sorted(
        {
            NURSERY_CUE_ASSOCIATION_OUTPUT,
            NURSERY_CUE_ASSOCIATION_CLAIM,
            f"{RECEIPT_ROOT}/{work_id}",
        }
    )
    scope = spec.get("scope")
    actual = scope.get("write_paths") if isinstance(scope, Mapping) else None
    if actual != expected:
        raise PublicationError(
            "Cue-association effective scientific write scope is not exact"
        )


@contextmanager
def _isolated_nursery_cue_association_validator(
    worktree: Path,
) -> Iterator[Any]:
    """Load the cue-association validator only from one authority checkout."""

    authenticated_numpy = _load_authenticated_nursery_multiwell_v2_numpy()
    worktree = worktree.resolve(strict=True)
    validator_relative = NURSERY_CUE_ASSOCIATION_VALIDATOR
    validator_path = _repo_path(
        worktree,
        validator_relative,
        "Cue-association numeric validator",
    )
    worktree_text = str(worktree)
    previous_path = list(sys.path)
    previous_experiments = {
        name: module
        for name, module in sys.modules.items()
        if name == "experiments" or name.startswith("experiments.")
    }
    validator_name = (
        "foundation_result_publisher_nursery_cue_association_validator_"
        f"{_sha256_bytes(str(validator_path).encode())[:12]}"
    )
    missing = object()
    previous_validator = sys.modules.pop(validator_name, missing)

    isolated_tail: list[str] = []
    publisher_relative = Path(
        "experiments/lm_core/command_center/scientific_result_publisher.py"
    )
    for entry in previous_path:
        try:
            resolved = Path(entry or os.getcwd()).resolve()
        except OSError:
            resolved = None
        if resolved == worktree:
            continue
        if resolved is not None and (resolved / publisher_relative).is_file():
            continue
        isolated_tail.append(entry)

    for name in previous_experiments:
        sys.modules.pop(name, None)
    sys.path[:] = [worktree_text, *isolated_tail]
    namespace = types.ModuleType("experiments")
    namespace.__package__ = "experiments"
    namespace.__path__ = [str(worktree / "experiments")]
    sys.modules["experiments"] = namespace
    importlib.invalidate_caches()

    try:
        try:
            module_spec = importlib.util.spec_from_file_location(
                validator_name,
                validator_path,
            )
            if module_spec is None or module_spec.loader is None:
                raise PublicationError(
                    f"cannot load governed protocol module {validator_path}"
                )
            validator = importlib.util.module_from_spec(module_spec)
            sys.modules[validator_name] = validator
            module_spec.loader.exec_module(validator)
            if not sys.path or sys.path[0] != worktree_text:
                raise PublicationError(
                    "Cue-association authority worktree lost import-path precedence"
                )

            cue_package = NURSERY_CUE_ASSOCIATION_PACKAGE
            v2_package = "experiments.lm_core.nursery_multiwell_append_recall_v2"
            loaded = {
                "lm_core package": (
                    sys.modules.get("experiments.lm_core"),
                    "experiments/lm_core/__init__.py",
                ),
                "cue-association package": (
                    sys.modules.get(cue_package),
                    f"{cue_package.replace('.', '/')}/__init__.py",
                ),
                "cue-association model": (
                    getattr(validator, "model", None),
                    f"{cue_package.replace('.', '/')}/model.py",
                ),
                "cue-association runner": (
                    getattr(validator, "runner", None),
                    f"{cue_package.replace('.', '/')}/runner.py",
                ),
                "cue-association validator": (validator, validator_relative),
                "V2 package": (
                    sys.modules.get(v2_package),
                    f"{v2_package.replace('.', '/')}/__init__.py",
                ),
                "V2 model": (
                    getattr(getattr(validator, "model", None), "v2", None),
                    f"{v2_package.replace('.', '/')}/model.py",
                ),
            }
            if NURSERY_CUE_ASSOCIATION_BASE_PACKAGE is not None:
                base_package = NURSERY_CUE_ASSOCIATION_BASE_PACKAGE
                loaded.update(
                    {
                        "base cue-association package": (
                            sys.modules.get(base_package),
                            f"{base_package.replace('.', '/')}/__init__.py",
                        ),
                        "base cue-association model": (
                            sys.modules.get(f"{base_package}.model"),
                            f"{base_package.replace('.', '/')}/model.py",
                        ),
                        "base cue-association runner": (
                            sys.modules.get(f"{base_package}.runner"),
                            f"{base_package.replace('.', '/')}/runner.py",
                        ),
                        "base cue-association validator": (
                            sys.modules.get(f"{base_package}.validate_results"),
                            f"{base_package.replace('.', '/')}/validate_results.py",
                        ),
                    }
                )
            namespace_paths = [
                Path(row).resolve()
                for row in getattr(sys.modules.get("experiments"), "__path__", ())
            ]
            if namespace_paths != [(worktree / "experiments").resolve()]:
                raise PublicationError(
                    "Cue-association authority import namespace admitted a fallback checkout"
                )
            for label, (module, relative) in loaded.items():
                origin = getattr(module, "__file__", None)
                expected = (worktree / relative).resolve()
                if not isinstance(origin, str) or Path(origin).resolve() != expected:
                    raise PublicationError(
                        f"{label} did not load from the authority worktree"
                    )
            model_name = f"{cue_package}.model"
            runner_name = f"{cue_package}.runner"
            v2_model_name = f"{v2_package}.model"
            if (
                getattr(validator, "model", None) is not sys.modules.get(model_name)
                or getattr(validator, "runner", None)
                is not sys.modules.get(runner_name)
                or getattr(validator.runner, "model", None)
                is not getattr(validator, "model", None)
                or getattr(validator.model, "v2", None)
                is not sys.modules.get(v2_model_name)
            ):
                raise PublicationError(
                    "Cue-association validator dependency identity crossed worktrees"
                )
            numpy_modules: tuple[Any, ...] = (
                validator.model,
                validator.runner,
                validator.model.v2,
            )
            if NURSERY_CUE_ASSOCIATION_BASE_PACKAGE is not None:
                base_package = NURSERY_CUE_ASSOCIATION_BASE_PACKAGE
                base_model = sys.modules.get(f"{base_package}.model")
                base_runner = sys.modules.get(f"{base_package}.runner")
                base_validator = sys.modules.get(
                    f"{base_package}.validate_results"
                )
                if (
                    getattr(validator, "v1", None) is not base_validator
                    or getattr(validator.runner, "v1", None) is not base_runner
                    or getattr(validator.model, NURSERY_CUE_ASSOCIATION_BASE_MODEL_ATTRIBUTE, None) is not base_model
                ):
                    raise PublicationError(
                        "Cue-association successor did not retain its authority-exact base"
                    )
                numpy_modules = (
                    validator,
                    *numpy_modules,
                    base_model,
                    base_runner,
                )
            if any(
                getattr(module, "np", None) is not authenticated_numpy
                for module in numpy_modules
            ):
                raise PublicationError(
                    "Cue-association validator did not retain authenticated NumPy"
                )
        except PublicationError:
            raise
        except Exception as exc:
            detail = str(exc).strip() or type(exc).__name__
            raise PublicationError(
                f"cannot load isolated cue-association validator: {detail}"
            ) from exc
        yield validator
    finally:
        for name in list(sys.modules):
            if name == "experiments" or name.startswith("experiments."):
                sys.modules.pop(name, None)
        sys.modules.update(previous_experiments)
        if previous_validator is missing:
            sys.modules.pop(validator_name, None)
        else:
            sys.modules[validator_name] = previous_validator
        sys.path[:] = previous_path
        importlib.invalidate_caches()


def _nursery_cue_association_stdout_bytes(
    *,
    result_sha256: str,
    terminal_token: str,
) -> bytes:
    return (
        json.dumps(
            {
                "result_sha256": result_sha256,
                "terminal_token": terminal_token,
            },
            sort_keys=True,
        )
        + "\n"
    ).encode("utf-8")


def _validate_nursery_cue_association_frontier_bound(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    """Validate the exact four-file cue-association frontier result."""

    del candidate
    _validate_nursery_cue_association_write_scope(spec)
    executable_authority = _authenticate_nursery_cue_association_executable_python(
        worktree,
        str(receipt.get("authority_commit")),
    )
    dependencies = list(spec.get("dependencies", []))
    if any(not isinstance(row, Mapping) for row in dependencies):
        raise PublicationError("Cue-association WorkSpec dependency shape drifted")
    missing_dependencies = [
        row
        for row in NURSERY_CUE_ASSOCIATION_REQUIRED_DEPENDENCIES
        if row not in dependencies
    ]
    if missing_dependencies:
        raise PublicationError(
            "Cue-association WorkSpec lacks an exact required Decision"
        )
    expected_argv = [
        "experiments/lm_core/run_exact_python.sh",
        NURSERY_CUE_ASSOCIATION_RUNNER,
        "--mode",
        "governed",
        "--out-dir",
        NURSERY_CUE_ASSOCIATION_OUTPUT,
        "--lease-claim",
        NURSERY_CUE_ASSOCIATION_CLAIM,
    ]
    if (
        command.get("command_id") != NURSERY_CUE_ASSOCIATION_COMMAND_ID
        or command.get("argv") != expected_argv
        or command.get("cwd") != "."
        or receipt.get("command_id") != NURSERY_CUE_ASSOCIATION_COMMAND_ID
    ):
        raise PublicationError("Cue-association governed command identity drifted")
    if (
        spec.get("question", {}).get("protocol_evidence_id")
        != NURSERY_CUE_ASSOCIATION_PROTOCOL_ID
    ):
        raise PublicationError("Cue-association protocol identity drifted")
    claims = spec.get("claim_ceiling")
    if (
        not isinstance(claims, list)
        or len(claims) != 1
        or not isinstance(claims[0], Mapping)
        or claims[0].get("claim_id")
        != NURSERY_CUE_ASSOCIATION_CLAIM_ID
        or claims[0].get("max_rung") != 0
    ):
        raise PublicationError("Cue-association scientific claim ceiling drifted")

    prereg_artifact = _git_blob_artifact(
        worktree,
        str(receipt["authority_commit"]),
        NURSERY_CUE_ASSOCIATION_PREREG,
    )
    prereg_path = _repo_path(
        worktree,
        NURSERY_CUE_ASSOCIATION_PREREG,
        "Cue-association preregistration",
    )
    prereg = _strict_json_file(
        prereg_path,
        "Cue-association preregistration",
        max_bytes=2 * 1024 * 1024,
        sealed=False,
    )
    if (
        _sha256_file(prereg_path) != prereg_artifact["sha256"]
        or prereg.get("schema")
        != NURSERY_CUE_ASSOCIATION_PREREG_SCHEMA
        or prereg.get("experiment_id") != NURSERY_CUE_ASSOCIATION_EXPERIMENT_ID
        or prereg.get("protocol_evidence_id") != NURSERY_CUE_ASSOCIATION_PROTOCOL_ID
        or prereg.get("status") != NURSERY_CUE_ASSOCIATION_PREREG_STATUS
        or prereg.get("hypothesis_id") != "LMHYP-0035"
        or prereg.get("execution", {}).get("command_id")
        != NURSERY_CUE_ASSOCIATION_COMMAND_ID
        or prereg.get("execution", {}).get("synthetic_seed") != 990307
        or prereg.get("execution", {}).get("internal_timeout_seconds") != 480
        or prereg.get("execution", {}).get("external_timeout_seconds_max") != 600
        or prereg.get("storage", {}).get("output_files_exact")
        != ["result.json", "EXPERIMENT_JOURNAL.md", "output-manifest.json", "COMPLETE.json"]
        or prereg.get("storage", {}).get("output_bytes_max")
        != NURSERY_CUE_ASSOCIATION_MAX_BYTES
        or prereg.get("terminal_tokens_in_order")
        != list(NURSERY_CUE_ASSOCIATION_TOKENS)
    ):
        raise PublicationError("Cue-association preregistration bindings drifted")

    claim = _artifact(worktree, NURSERY_CUE_ASSOCIATION_CLAIM)
    claim_value = _strict_json_file(
        _repo_path(
            worktree,
            NURSERY_CUE_ASSOCIATION_CLAIM,
            "Cue-association execution claim",
        ),
        "Cue-association execution claim",
        max_bytes=2 * 1024 * 1024,
    )
    expected_claim = {
        "credit": False,
        "experiment_id": NURSERY_CUE_ASSOCIATION_EXPERIMENT_ID,
        "output_directory": NURSERY_CUE_ASSOCIATION_OUTPUT,
        "preregistration_sha256": prereg_artifact["sha256"],
        "protocol_evidence_id": NURSERY_CUE_ASSOCIATION_PROTOCOL_ID,
        "schema": NURSERY_CUE_ASSOCIATION_CLAIM_SCHEMA,
        "work_id": spec.get("work_id"),
        "work_spec_sha256": spec.get("object_sha256"),
    }
    if claim_value != expected_claim:
        raise PublicationError("Cue-association execution claim differs")

    output = _repo_path(
        worktree,
        NURSERY_CUE_ASSOCIATION_OUTPUT,
        "Cue-association output",
    )
    inventory = _inventory_tree(
        output,
        NURSERY_CUE_ASSOCIATION_OUTPUT,
        allowed_directories=set(),
    )
    expected_paths = {
        "result.json",
        "EXPERIMENT_JOURNAL.md",
        "output-manifest.json",
        "COMPLETE.json",
    }
    corpus_bytes = sum(row["bytes"] for row in inventory)
    if (
        {row["relative_path"] for row in inventory} != expected_paths
        or len(inventory) != NURSERY_CUE_ASSOCIATION_MAX_FILES
        or corpus_bytes > NURSERY_CUE_ASSOCIATION_MAX_BYTES
    ):
        raise PublicationError("Cue-association corpus path or byte census drifted")
    by_relative = {row["relative_path"]: row for row in inventory}
    result = _strict_json_file(
        output / "result.json",
        "Cue-association result",
        max_bytes=NURSERY_CUE_ASSOCIATION_MAX_BYTES,
    )
    completion = _strict_json_file(
        output / "COMPLETE.json",
        "Cue-association completion",
        max_bytes=2 * 1024 * 1024,
    )
    try:
        with _isolated_nursery_cue_association_validator(worktree) as validator:
            validated = validator.validate_corpus(output, governed=True)
    except Exception as exc:
        detail = str(exc).strip() or type(exc).__name__
        raise PublicationError(
            f"Cue-association numeric evidence does not recompute: {detail}"
        ) from exc
    if validated != result:
        raise PublicationError("validated cue-association result bytes differ")

    token = result.get("summary", {}).get("terminal_token")
    expected_completion = {
        "credit": False,
        "output_manifest_sha256": by_relative["output-manifest.json"]["sha256"],
        "result_sha256": by_relative["result.json"]["sha256"],
        "schema": NURSERY_CUE_ASSOCIATION_COMPLETE_SCHEMA,
        "terminal_token": token,
    }
    if (
        token not in NURSERY_CUE_ASSOCIATION_TOKENS
        or completion != expected_completion
        or result.get("schema")
        != NURSERY_CUE_ASSOCIATION_RESULT_SCHEMA
        or result.get("experiment_id") != NURSERY_CUE_ASSOCIATION_EXPERIMENT_ID
        or result.get("protocol_id") != NURSERY_CUE_ASSOCIATION_PROTOCOL_ID
        or result.get("command_id") != NURSERY_CUE_ASSOCIATION_COMMAND_ID
        or result.get("governed") is not True
        or result.get("scientific_credit") is not False
        or result.get("status") != "scientific_execution_complete"
        or result.get("claim_ceiling") != prereg.get("claim_ceiling")
        or result.get("configuration", {}).get("unit_count") != 4
        or result.get("configuration", {}).get("master_seed_text")
        != prereg.get("execution", {}).get("master_seed_text")
        or result.get("custody", {}).get("work_id") != spec.get("work_id")
        or result.get("custody", {}).get("work_spec_sha256")
        != spec.get("object_sha256")
    ):
        raise PublicationError("Cue-association terminal result envelope drifted")
    expected_stdout = _nursery_cue_association_stdout_bytes(
        result_sha256=by_relative["result.json"]["sha256"],
        terminal_token=str(token),
    )
    stdout_receipt = receipt.get("stdout")
    if (
        not isinstance(stdout_receipt, Mapping)
        or stdout_receipt.get("bytes") != len(expected_stdout)
        or stdout_receipt.get("sha256") != _sha256_bytes(expected_stdout)
    ):
        raise PublicationError(
            "Cue-association execution stdout is not bound to the terminal result"
        )
    dependency_map = {
        row["decision_sha256"]: dict(row)
        for row in dependencies
        if isinstance(row.get("decision_sha256"), str)
    }
    protocol_seals: dict[str, Any] = {
        "executable_python_authority": executable_authority,
        "execution_stdout": {
            "bytes": len(expected_stdout),
            "sha256": _sha256_bytes(expected_stdout),
        },
        "preregistration": prereg_artifact,
        "protocol_id": NURSERY_CUE_ASSOCIATION_PROTOCOL_ID,
        "publisher_activation_authority": dependency_map[
            NURSERY_CUE_ASSOCIATION_PUBLISHER_ACTIVATION_DEPENDENCY[
                "decision_sha256"
            ]
        ],
        "publisher_source_authority": dependency_map[
            NURSERY_CUE_ASSOCIATION_PUBLISHER_SOURCE_DEPENDENCY[
                "decision_sha256"
            ]
        ],
        "v2_result_authority": dependency_map[
            NURSERY_CUE_ASSOCIATION_V2_RESULT_DEPENDENCY["decision_sha256"]
        ],
    }
    if len(NURSERY_CUE_ASSOCIATION_REQUIRED_DEPENDENCIES) > 3:
        protocol_seals["successor_decision_authorities"] = {
            row["decision_sha256"]: dependency_map[row["decision_sha256"]]
            for row in NURSERY_CUE_ASSOCIATION_REQUIRED_DEPENDENCIES[3:]
        }
    return ProtocolResult(
        output_directory=NURSERY_CUE_ASSOCIATION_OUTPUT,
        lease_claim=claim,
        source_manifest=_artifact(
            worktree,
            by_relative["output-manifest.json"]["path"],
        ),
        primary_result=_artifact(worktree, by_relative["result.json"]["path"]),
        completion=_artifact(worktree, by_relative["COMPLETE.json"]["path"]),
        corpus_inventory=tuple(inventory),
        corpus_bytes=corpus_bytes,
        max_output_bytes=NURSERY_CUE_ASSOCIATION_MAX_BYTES,
        protocol_seals=protocol_seals,
    )


def _validate_nursery_cue_association_frontier_v1(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    with _use_nursery_cue_association_binding(
        NURSERY_CUE_ASSOCIATION_V1_BINDING
    ):
        return _validate_nursery_cue_association_frontier_bound(
            worktree, spec, candidate, receipt, command
        )


def _validate_nursery_cue_association_frontier_v1_1(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    with _use_nursery_cue_association_binding(
        NURSERY_CUE_ASSOCIATION_V1_1_BINDING
    ):
        return _validate_nursery_cue_association_frontier_bound(
            worktree, spec, candidate, receipt, command
        )


def _validate_nursery_cue_association_frontier_v1_2(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    with _use_nursery_cue_association_binding(
        NURSERY_CUE_ASSOCIATION_V1_2_BINDING
    ):
        return _validate_nursery_cue_association_frontier_bound(
            worktree, spec, candidate, receipt, command
        )


PROTOCOL_ADAPTERS[NURSERY_CUE_ASSOCIATION_PROTOCOL_ID] = (
    _validate_nursery_cue_association_frontier_v1
)
PROTOCOL_ADAPTERS[NURSERY_CUE_ASSOCIATION_V1_1_PROTOCOL_ID] = (
    _validate_nursery_cue_association_frontier_v1_1
)
PROTOCOL_ADAPTERS[NURSERY_CUE_ASSOCIATION_V1_2_PROTOCOL_ID] = (
    _validate_nursery_cue_association_frontier_v1_2
)


def _validate_nursery_cue_association_frontier_v1_4(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    with _use_nursery_cue_association_binding(NURSERY_CUE_ASSOCIATION_V1_4_BINDING):
        return _validate_nursery_cue_association_frontier_bound(
            worktree, spec, candidate, receipt, command
        )


PROTOCOL_ADAPTERS[NURSERY_CUE_ASSOCIATION_V1_4_PROTOCOL_ID] = (
    _validate_nursery_cue_association_frontier_v1_4
)


def _validate_sh06_frozen_transformer_hybrid_v1(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    from experiments.lm_core.substrate_hybrid.sh06_publication.validator import (
        validate_for_publication,
    )
    return validate_for_publication(worktree, spec, candidate, receipt, command)


PROTOCOL_ADAPTERS["SH06_FROZEN_TRANSFORMER_HYBRID_V1"] = (
    _validate_sh06_frozen_transformer_hybrid_v1
)


def _validate_rr02_qwen_hybrid_learning_v1(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    from experiments.lm_core.substrate_hybrid.rr02_hybrid_learning_v1.publication import (
        validate_for_publication,
    )
    return validate_for_publication(worktree, spec, candidate, receipt, command)


PROTOCOL_ADAPTERS["RR02_QWEN_HYBRID_LEARNING_V1"] = _validate_rr02_qwen_hybrid_learning_v1


def _validate_rr02_qwen_hybrid_learning_v2(
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
) -> ProtocolResult:
    from experiments.lm_core.substrate_hybrid.rr02_hybrid_learning_v2.publication import (
        validate_for_publication,
    )
    return validate_for_publication(worktree, spec, candidate, receipt, command)


PROTOCOL_ADAPTERS["RR02_QWEN_HYBRID_LEARNING_V2"] = _validate_rr02_qwen_hybrid_learning_v2


def _run_directory(coord_home: Path, work_id: str, run_id: str) -> Path:
    if WORK_ID.fullmatch(work_id) is None or RUN_ID.fullmatch(run_id) is None:
        raise PublicationError("invalid scientific work/run identity")
    try:
        base = coord_home.resolve(strict=True)
    except OSError as exc:
        raise PublicationError("coordination root is unavailable") from exc
    current = base
    for part in ("research-runtime-v1", "runs", work_id, run_id):
        current = current / part
        try:
            info = current.stat(follow_symlinks=False)
        except OSError as exc:
            raise PublicationError("scientific run directory is unavailable") from exc
        if current.is_symlink() or not stat.S_ISDIR(info.st_mode):
            raise PublicationError("scientific run directory traverses unsafe custody")
    try:
        resolved = current.resolve(strict=True)
    except OSError as exc:  # pragma: no cover - component checks above own this path
        raise PublicationError("scientific run directory is unavailable") from exc
    if base not in (resolved, *resolved.parents):
        raise PublicationError("scientific run directory escapes coordination custody")
    return resolved


def _locate_worktree(run_dir: Path, work_id: str, run_id: str) -> tuple[Path, bytes, dict[str, Any]]:
    receipt_path = run_dir / "receipt.json"
    info = _sealed_regular(receipt_path, "operational execution receipt")
    if info.st_size <= 0 or info.st_size > MAX_OPERATIONAL_RECEIPT_BYTES:
        raise PublicationError("operational execution receipt exceeds its fixed byte ceiling")
    raw = receipt_path.read_bytes()
    receipt = _strict_json_bytes(raw, "operational execution receipt")
    if not isinstance(receipt, dict):
        raise PublicationError("operational execution receipt is not an object")
    if raw != _stable_bytes(receipt):
        raise PublicationError("operational execution receipt is not canonical Foundation JSON")
    if receipt.get("work_id") != work_id or receipt.get("run_id") != run_id:
        raise PublicationError("operational receipt path and identity disagree")
    value = receipt.get("worktree")
    if not isinstance(value, str):
        raise PublicationError("operational receipt has no execution worktree")
    worktree = Path(value)
    if worktree.is_symlink() or not worktree.is_dir():
        raise PublicationError("execution worktree is unavailable or symlinked")
    resolved = worktree.resolve(strict=True)
    if _git(resolved, "rev-parse", "--show-toplevel") != str(resolved):
        raise PublicationError("operational worktree path is not its Git root")
    return resolved, raw, receipt


def _validate_linked_worktree_custody(
    repo_root: Path,
    worktree: Path,
    receipt: Mapping[str, Any],
) -> None:
    if worktree == repo_root or not (worktree / ".git").is_file():
        raise PublicationError("scientific publication refuses the canonical/non-linked worktree")
    branch = _git(worktree, "branch", "--show-current")
    if (
        not branch
        or branch != receipt.get("branch")
        or not branch.startswith("codex/run-")
        or branch in {"main", "master"}
    ):
        raise PublicationError("execution worktree branch differs from isolated custody")
    listed = _run(["git", "worktree", "list", "--porcelain", "-z"], repo_root, binary=True)
    fields = listed.stdout.split(b"\0")
    entries: list[dict[str, str]] = []
    current: dict[str, str] = {}
    for raw in fields:
        if not raw:
            if current:
                entries.append(current)
                current = {}
            continue
        try:
            line = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise PublicationError("Git worktree registry contains a non-UTF-8 field") from exc
        key, _, value = line.partition(" ")
        current[key] = value
    if current:
        entries.append(current)
    matches = [
        row
        for row in entries
        if row.get("worktree") == str(worktree)
        and row.get("branch") == f"refs/heads/{branch}"
    ]
    if len(matches) != 1:
        raise PublicationError("execution worktree is absent from exact linked-worktree custody")


def _publication_directory(run_dir: Path) -> Path:
    path = run_dir / "scientific-result-publication-v1"
    try:
        path.mkdir(mode=0o700, exist_ok=True)
    except OSError as exc:
        raise PublicationError("cannot create result-publication journal") from exc
    if path.is_symlink() or not path.is_dir():
        raise PublicationError("result-publication journal is unsafe")
    return path


def _acquire_fence(
    publication_dir: Path,
    *,
    work_id: str,
    run_id: str,
    runtime_file_sha256: str,
    recover: bool,
) -> int:
    complete = publication_dir / "30-sealed.json"
    if complete.exists():
        raise PublicationError("scientific result was already published; replay refused")
    lock_path = publication_dir / "publication.lock"
    lock_value = {
        "credit": False,
        "run_id": run_id,
        "runtime_receipt_file_sha256": runtime_file_sha256,
        "schema": JOURNAL_SCHEMA,
        "stage": "publication_fence",
        "work_id": work_id,
    }
    lock_value["record_sha256"] = _sha256_bytes(_stable_bytes(lock_value))
    raw = _stable_bytes(lock_value)
    flags = os.O_RDWR | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        descriptor = os.open(lock_path, flags, 0o444)
    except FileExistsError:
        if not recover:
            raise PublicationError(
                "result publication has an existing fence; explicit exact recovery is required"
            )
        expected_info = _sealed_regular(lock_path, "result-publication recovery fence")
        flags = os.O_RDONLY
        if hasattr(os, "O_NOFOLLOW"):
            flags |= os.O_NOFOLLOW
        descriptor = os.open(lock_path, flags)
        opened = os.fstat(descriptor)
        if (
            opened.st_ino != expected_info.st_ino
            or opened.st_dev != expected_info.st_dev
            or opened.st_nlink != 1
            or opened.st_mode & 0o222
            or not stat.S_ISREG(opened.st_mode)
        ):
            os.close(descriptor)
            raise PublicationError("result-publication recovery fence changed while opening")
        existing = os.read(descriptor, max(1, len(raw) + 1))
        if existing != raw:
            os.close(descriptor)
            raise PublicationError("result-publication recovery fence identity mismatch")
    else:
        with os.fdopen(descriptor, "r+b", closefd=False) as handle:
            os.fchmod(handle.fileno(), 0o444)
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
            handle.seek(0)
        parent = os.open(publication_dir, os.O_RDONLY)
        try:
            os.fsync(parent)
        finally:
            os.close(parent)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError as exc:
        os.close(descriptor)
        raise PublicationError("another result publisher owns the exact run fence") from exc
    return descriptor


def _journal(
    path: Path,
    value: Mapping[str, Any],
    *,
    recover: bool,
) -> dict[str, Any]:
    expected = dict(value)
    stage = expected.get("stage")
    if not isinstance(stage, str):
        raise PublicationError(f"publication stage is absent: {path.name}")
    if path.exists():
        if not recover:
            raise PublicationError(f"publication stage already exists: {path.name}")
        observed = _read_closed_record(path, path.name)
        _validate_journal_record(observed, stage, path.name)
        comparison = dict(observed)
        comparison.pop("record_sha256")
        if comparison != expected:
            raise PublicationError(f"publication recovery stage differs: {path.name}")
        return observed
    written = _write_exclusive(path, expected)
    _validate_journal_record(written, stage, path.name)
    return written


def _record_incident(
    run_dir: Path,
    *,
    work_id: str,
    run_id: str,
    reason: str,
    runtime_file_sha256: str | None,
) -> dict[str, Any] | None:
    path = run_dir / "scientific-result-incident.json"
    if path.exists():
        return None
    value = {
        "credit": False,
        "incident_at": _utc_now(),
        "reason": reason[:8192],
        "run_id": run_id,
        "runtime_receipt_file_sha256": runtime_file_sha256,
        "schema": INCIDENT_SCHEMA,
        "scientific_result_credit": False,
        "work_id": work_id,
    }
    try:
        return _write_exclusive(path, value)
    except PublicationError:
        return None


def publication_status(coord_home: Path, work_id: str, run_id: str) -> dict[str, Any]:
    run_dir = _run_directory(coord_home, work_id, run_id)
    publication_dir = run_dir / "scientific-result-publication-v1"
    stages: list[str] = []
    diagnostics: list[str] = []
    values: dict[str, dict[str, Any]] = {}
    expected = [
        "00-prepared.json",
        "10-evidence-committed.json",
        "15-receipt-plan.json",
        "20-receipt-committed.json",
        "30-sealed.json",
    ]
    stage_by_name = {
        "00-prepared.json": "prepared",
        "10-evidence-committed.json": "evidence_committed",
        "15-receipt-plan.json": "receipt_planned",
        "20-receipt-committed.json": "receipt_committed",
        "30-sealed.json": "sealed",
    }
    if publication_dir.is_dir() and not publication_dir.is_symlink():
        stages = sorted(path.name for path in publication_dir.glob("*.json"))
        for name in stages:
            try:
                value = _read_closed_record(publication_dir / name, f"status {name}")
                stage = stage_by_name.get(name)
                if stage is None:
                    raise PublicationError("unexpected publication-stage record")
                _validate_journal_record(value, stage, f"status {name}")
                if value.get("work_id") != work_id or value.get("run_id") != run_id:
                    raise PublicationError("journal authority identity differs")
                values[name] = value
            except PublicationError as exc:
                diagnostics.append(f"{name}: {exc}")
    if stages == expected and not diagnostics:
        prepared = values["00-prepared.json"]
        evidence = values["10-evidence-committed.json"]
        plan = values["15-receipt-plan.json"]
        committed = values["20-receipt-committed.json"]
        sealed = values["30-sealed.json"]
        if not (
            prepared["manifest_sha256"]
            == evidence["manifest_sha256"]
            == sealed["publisher_manifest_sha256"]
            and evidence["evidence_commit"]
            == plan["evidence_commit"]
            == sealed["evidence_commit"]
            and evidence["evidence_tree"] == sealed["evidence_tree"]
            and plan["run_receipt_sha256"]
            == committed["run_receipt_sha256"]
            == sealed["run_receipt_sha256"]
            and committed["run_receipt_commit"] == sealed["run_receipt_commit"]
            and committed["run_receipt_tree"] == sealed["run_receipt_tree"]
        ):
            diagnostics.append("publication journal stages are not cross-bound")
    complete = stages == expected and not diagnostics
    return {
        "credit": False,
        "diagnostics": diagnostics,
        "incident": (run_dir / "scientific-result-incident.json").exists(),
        "publication_complete": complete,
        "run_id": run_id,
        "stages": stages,
        "work_id": work_id,
    }


def _validate_orphaned_receipt_record(
    worktree: Path,
    record: Mapping[str, Any],
    *,
    work_id: str,
    run_id: str,
    evidence_commit: str,
    receipt_path: str,
) -> dict[str, Any]:
    validated = work_objects.validate_record(worktree, dict(record))
    if (
        validated.get("work_id") != work_id
        or validated.get("execution", {}).get("execution_id") != run_id
        or validated.get("prepublication_commit") != evidence_commit
        or work_objects.object_relative_path(validated).as_posix() != receipt_path
    ):
        raise PublicationError("orphaned RunReceipt authority identity differs")
    records = work_objects.load_affected_objects(
        worktree, work_id, verify_git=False
    )
    closures = work_objects.validate_dependency_closure(records, work_id)
    closure = closures[work_id]
    receipts = closure.get("run_receipts", [])
    if [row.get("object_sha256") for row in receipts] != [validated["object_sha256"]]:
        raise PublicationError("orphaned RunReceipt is not the sole local receipt")
    for row in records:
        if row.get("object_sha256") != validated["object_sha256"]:
            work_objects.validate_introductions(worktree, row)
    work_objects.validate_git_causality(worktree, records)
    projection = work_objects.project_work(records, work_id)
    if not _is_exact_receipt_submitted_projection(
        projection, closure["work_spec"]
    ):
        raise PublicationError("orphaned RunReceipt does not refine the governed closure")
    return closure["work_spec"]


def _load_committed_receipt_spec(
    worktree: Path,
    work_id: str,
    record: Mapping[str, Any],
) -> dict[str, Any]:
    records = work_objects.load_affected_objects(worktree, work_id, verify_git=True)
    closures = work_objects.validate_dependency_closure(records, work_id)
    closure = closures[work_id]
    if [row.get("object_sha256") for row in closure.get("run_receipts", [])] != [
        record.get("object_sha256")
    ]:
        raise PublicationError("committed RunReceipt is not the sole governed receipt")
    return closure["work_spec"]


def _recover_orphaned_receipt_leaf(
    worktree: Path,
    publication_dir: Path,
    *,
    work_id: str,
    run_id: str,
    expected_manifest_sha256: str,
    expected_work_spec_sha256: str,
) -> tuple[dict[str, Any], dict[str, Any]] | None:
    plan_path = publication_dir / "15-receipt-plan.json"
    committed_path = publication_dir / "20-receipt-committed.json"
    if not plan_path.exists() or committed_path.exists():
        return None
    plan = _read_closed_record(plan_path, "receipt recovery plan")
    _validate_journal_record(plan, "receipt_planned", "receipt recovery plan")
    evidence_commit = str(plan.get("evidence_commit"))
    receipt_path = str(plan.get("run_receipt_path"))
    receipt_sha = str(plan.get("run_receipt_sha256"))
    current = _git(worktree, "rev-parse", "HEAD")
    if current != evidence_commit:
        return None
    destination = _prospective_repo_path(
        worktree, receipt_path, "orphaned RunReceipt"
    )
    if not destination.exists():
        # A crash directly after the durable plan may precede creation of both
        # the authority-object leaf and its parent directories.  This is not an
        # orphan yet; deterministic reconstruction may proceed.
        return None
    try:
        orphan_info = destination.stat(follow_symlinks=False)
    except OSError as exc:
        raise PublicationError("orphaned RunReceipt is unavailable") from exc
    if (
        destination.is_symlink()
        or not stat.S_ISREG(orphan_info.st_mode)
        or orphan_info.st_nlink != 1
    ):
        raise PublicationError("orphaned RunReceipt is not a singly linked regular file")
    raw = destination.read_bytes()
    value = _strict_json_bytes(raw, "orphaned RunReceipt")
    if (
        not isinstance(value, dict)
        or value.get("object_sha256") != receipt_sha
        or work_objects.object_sha256(value) != receipt_sha
        or value.get("prepublication_commit") != evidence_commit
        or value.get("work_spec_sha256") != expected_work_spec_sha256
        or not isinstance(value.get("sealed_manifest"), dict)
        or value["sealed_manifest"].get("sha256") != expected_manifest_sha256
        or not isinstance(value.get("execution"), dict)
        or value["execution"].get("execution_id") != run_id
    ):
        raise PublicationError("orphaned RunReceipt differs from its recovery plan")
    if (
        plan.get("work_id") != work_id
        or plan.get("run_id") != run_id
        or plan.get("evidence_commit") != evidence_commit
        or work_objects.object_relative_path(value).as_posix() != receipt_path
    ):
        raise PublicationError("orphaned RunReceipt recovery plan identity differs")
    os.chmod(destination, 0o444, follow_symlinks=False)
    descriptor = os.open(destination, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    _sealed_regular(destination, "orphaned RunReceipt after recovery seal")
    if destination.read_bytes() != raw:
        raise PublicationError("orphaned RunReceipt changed while being sealed")
    spec = _validate_orphaned_receipt_record(
        worktree,
        value,
        work_id=work_id,
        run_id=run_id,
        evidence_commit=evidence_commit,
        receipt_path=receipt_path,
    )
    changed = _changed_paths(worktree)
    if changed != [receipt_path]:
        raise PublicationError("orphaned RunReceipt recovery sees unrelated worktree drift")
    _run(["git", "add", "--", receipt_path], worktree)
    staged = _git(worktree, "diff", "--cached", "--name-only", "HEAD").splitlines()
    if staged != [receipt_path]:
        raise PublicationError("orphaned RunReceipt did not stage alone")
    _git_commit(worktree, f"research: publish scientific RunReceipt {work_id}")
    return value, spec


def _completed_publication_values(
    *,
    work_id: str,
    run_id: str,
    evidence_commit: str,
    evidence_tree: str,
    receipt_commit: str,
    receipt_tree: str,
    record: Mapping[str, Any],
) -> tuple[dict[str, Any], dict[str, Any]]:
    completed = {
        "credit": False,
        "evidence_commit": evidence_commit,
        "evidence_tree": evidence_tree,
        "publisher_manifest_sha256": record["sealed_manifest"]["sha256"],
        "result_review_required": True,
        "run_id": run_id,
        "run_receipt_commit": receipt_commit,
        "run_receipt_sha256": record["object_sha256"],
        "run_receipt_tree": receipt_tree,
        "schema": JOURNAL_SCHEMA,
        "stage": "sealed",
        "terminal_decision_required": True,
        "work_id": work_id,
    }
    result = {
        key: value for key, value in completed.items() if key not in {"schema", "stage"}
    }
    result["publication_status"] = "receipt_submitted"
    return completed, result


def _recover_after_receipt_plan(
    *,
    worktree: Path,
    publication_dir: Path,
    work_id: str,
    run_id: str,
    publisher_actor: str,
    runtime_file_sha256: str,
) -> dict[str, Any] | None:
    plan_path = publication_dir / "15-receipt-plan.json"
    committed_path = publication_dir / "20-receipt-committed.json"
    if not plan_path.exists():
        if committed_path.exists():
            raise PublicationError("RunReceipt commit journal exists without its plan")
        return None
    prepared = _read_closed_record(publication_dir / "00-prepared.json", "prepared journal")
    evidence = _read_closed_record(
        publication_dir / "10-evidence-committed.json", "evidence commit journal"
    )
    plan = _read_closed_record(plan_path, "receipt recovery plan")
    _validate_journal_record(prepared, "prepared", "prepared journal")
    _validate_journal_record(
        evidence, "evidence_committed", "evidence commit journal"
    )
    _validate_journal_record(plan, "receipt_planned", "receipt recovery plan")
    if (
        prepared.get("work_id") != work_id
        or prepared.get("run_id") != run_id
        or prepared.get("publisher_actor") != publisher_actor
        or prepared.get("runtime_receipt_file_sha256") != runtime_file_sha256
        or evidence.get("work_id") != work_id
        or evidence.get("run_id") != run_id
        or plan.get("work_id") != work_id
        or plan.get("run_id") != run_id
        or plan.get("evidence_commit") != evidence.get("evidence_commit")
        or prepared.get("manifest_sha256") != evidence.get("manifest_sha256")
    ):
        raise PublicationError("post-receipt recovery journal identity differs")
    evidence_commit = str(evidence.get("evidence_commit"))
    evidence_tree = str(evidence.get("evidence_tree"))
    if (
        HEX40.fullmatch(evidence_commit) is None
        or HEX40.fullmatch(evidence_tree) is None
        or _git(worktree, "rev-parse", f"{evidence_commit}^{{tree}}") != evidence_tree
    ):
        raise PublicationError("post-receipt recovery evidence seal differs")
    recovered = _recover_orphaned_receipt_leaf(
        worktree,
        publication_dir,
        work_id=work_id,
        run_id=run_id,
        expected_manifest_sha256=str(prepared["manifest_sha256"]),
        expected_work_spec_sha256=str(prepared["work_spec_sha256"]),
    )
    if recovered is not None:
        record, spec = recovered
    else:
        current = _git(worktree, "rev-parse", "HEAD")
        receipt_path = str(plan.get("run_receipt_path"))
        destination = _prospective_repo_path(
            worktree, receipt_path, "planned RunReceipt"
        )
        if current == evidence_commit and not destination.exists():
            return None
        if not destination.exists():
            raise PublicationError("planned RunReceipt is absent after evidence commit")
        record = _strict_json_file(destination, "planned RunReceipt")
        if (
            record.get("object_sha256") != plan.get("run_receipt_sha256")
            or work_objects.object_relative_path(record).as_posix() != receipt_path
        ):
            raise PublicationError("planned RunReceipt bytes/path differ")
        spec = _load_committed_receipt_spec(worktree, work_id, record)
    if (
        record.get("work_spec_sha256") != prepared.get("work_spec_sha256")
        or not isinstance(record.get("sealed_manifest"), dict)
        or record["sealed_manifest"].get("sha256") != prepared.get("manifest_sha256")
        or not isinstance(record.get("execution"), dict)
        or record["execution"].get("execution_id") != run_id
        or record.get("object_sha256") != plan.get("run_receipt_sha256")
        or spec.get("object_sha256") != prepared.get("work_spec_sha256")
    ):
        raise PublicationError("post-receipt recovery authority chain differs")
    receipt_commit, receipt_tree = _commit_run_receipt(
        worktree=worktree,
        publication_dir=publication_dir,
        spec=spec,
        record=record,
        evidence_commit=evidence_commit,
        recover=True,
    )
    completed, result = _completed_publication_values(
        work_id=work_id,
        run_id=run_id,
        evidence_commit=evidence_commit,
        evidence_tree=evidence_tree,
        receipt_commit=receipt_commit,
        receipt_tree=receipt_tree,
        record=record,
    )
    _journal(publication_dir / "30-sealed.json", completed, recover=True)
    return result


def _load_governance(
    worktree: Path,
    work_id: str,
    *,
    recover: bool,
) -> tuple[list[dict[str, Any]], dict[str, Any], dict[str, Any], dict[str, Any]]:
    records = work_objects.load_affected_objects(worktree, work_id, verify_git=True)
    closures = work_objects.validate_dependency_closure(records, work_id)
    closure = closures[work_id]
    spec = closure["work_spec"]
    candidate = closure["candidate"]
    if spec.get("gate") != "scientific" or candidate is None:
        raise PublicationError("result publisher requires a scientific WorkSpec and Candidate")
    controls = spec.get("controls", {})
    if (
        controls.get("require_immutable_run_receipt") is not True
        or controls.get("require_separate_executor") is not True
        or "result" not in controls.get("required_review_kinds", [])
    ):
        raise PublicationError("scientific WorkSpec lacks the result-refinement controls")
    projection = work_objects.project_work(records, work_id)
    execution_ready = (
        projection.get("stage") == "execution_ready"
        and projection.get("blockers") == []
    )
    receipt_submitted = recover and _is_exact_receipt_submitted_projection(
        projection, spec
    )
    if not execution_ready and not receipt_submitted:
        raise PublicationError(
            f"scientific WorkSpec is not publication-ready: {projection.get('stage')}"
        )
    if closure["run_receipts"] and not recover:
        raise PublicationError("scientific WorkSpec already has a RunReceipt; replay refused")
    work_objects.validate_candidate_git_seal(worktree, candidate)
    return records, closures, spec, candidate


def _validate_authority_snapshot(
    worktree: Path,
    authority_commit: str,
    records: Sequence[Mapping[str, Any]],
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
) -> None:
    by_digest = {str(row.get("object_sha256")): row for row in records}
    required: list[Mapping[str, Any]] = [spec, candidate]
    for dependency in spec.get("dependencies", []):
        for digest_field in ("work_spec_sha256", "decision_sha256"):
            row = by_digest.get(str(dependency.get(digest_field)))
            if row is None:
                raise PublicationError("scientific authority snapshot lacks a dependency object")
            required.append(row)
    for row in required:
        relative = work_objects.object_relative_path(row).as_posix()
        raw = _run(
            ["git", "show", f"{authority_commit}:{relative}"],
            worktree,
            binary=True,
            check=False,
        )
        if raw.returncode != 0 or raw.stdout != _stable_bytes(dict(row)):
            raise PublicationError(
                f"scientific authority did not contain exact {row.get('object_type')}: {relative}"
            )


def _protocol_id(spec: Mapping[str, Any]) -> str:
    value = spec.get("question", {}).get("protocol_evidence_id")
    if not isinstance(value, str):
        raise PublicationError("scientific WorkSpec has no reviewed result-publisher adapter")
    _protocol_adapter(value)
    return value


def _paths_within_scope(paths: Iterable[str], roots: Sequence[str]) -> None:
    for raw in paths:
        path = PurePosixPath(raw)
        if not any(
            path == PurePosixPath(root) or PurePosixPath(root) in path.parents
            for root in roots
        ):
            raise PublicationError(f"publication path escapes WorkSpec write scope: {raw}")


def _evidence_manifest(
    *,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    runtime_file_sha256: str,
    runtime_file_bytes: int,
    command: Mapping[str, Any],
    environment: Sequence[Mapping[str, Any]],
    protocol: ProtocolResult,
    evidence_paths: Mapping[str, str],
) -> dict[str, Any]:
    runtime = {
        "bytes": runtime_file_bytes,
        "path": evidence_paths["runtime"],
        "sha256": runtime_file_sha256,
    }
    streams = {
        name: {
            "bytes": int(receipt[name]["bytes"]),
            "path": evidence_paths[name],
            "sha256": str(receipt[name]["sha256"]),
        }
        for name in ("stdout", "stderr")
    }
    return {
        "candidate": {
            "content_inventory_merkle": work_objects.merkle_binding(
                candidate.get("content_inventory", [])
            ),
            "object_sha256": candidate["object_sha256"],
        },
        "command": {
            "command_id": command["command_id"],
            "command_sha256": _sha256_bytes(_stable_bytes(command)),
            "environment": list(environment),
            "environment_sha256": command["environment_sha256"],
        },
        "credit": False,
        "dependencies": list(spec.get("dependencies", [])),
        "executor": dict(receipt["executor"]),
        "lease_claim": _artifact_without_media(protocol.lease_claim),
        "operational_receipt": runtime,
        "protocol_seals": protocol.protocol_seals,
        "result": {
            "completion": _artifact_without_media(protocol.completion),
            "corpus_bytes": protocol.corpus_bytes,
            "corpus_file_count": len(protocol.corpus_inventory),
            "corpus_inventory": list(protocol.corpus_inventory),
            "corpus_merkle": work_objects.merkle_binding(protocol.corpus_inventory),
            "max_output_bytes": protocol.max_output_bytes,
            "output_directory": protocol.output_directory,
            "primary": _artifact_without_media(protocol.primary_result),
            "source_manifest": _artifact_without_media(protocol.source_manifest),
        },
        "runtime": {
            "authority_commit": receipt["authority_commit"],
            "authority_tree": receipt["authority_tree"],
            "execution_id": receipt["run_id"],
            "finished_at": receipt["finished_at"],
            "resources": dict(receipt["resources"]),
            "source_commit": receipt["source_commit_after"],
            "source_tree": receipt["source_tree_after"],
            "started_at": receipt["started_at"],
        },
        "schema": MANIFEST_SCHEMA,
        "state": "completed_corpus",
        "streams": streams,
        "work": {
            "display_id": spec["display_id"],
            "generation": spec["generation"],
            "work_id": spec["work_id"],
            "work_spec_sha256": spec["object_sha256"],
        },
    }


def _git_path_census(root: Path, revision: str, roots: Sequence[str]) -> list[str]:
    result = _run(
        ["git", "ls-tree", "-r", "--name-only", "-z", revision, "--", *roots],
        root,
        binary=True,
    )
    try:
        return sorted(item.decode("utf-8") for item in result.stdout.split(b"\0") if item)
    except UnicodeDecodeError as exc:
        raise PublicationError("committed evidence contains a non-UTF-8 path") from exc


def _verify_git_artifact(
    root: Path, revision: str, expected: Mapping[str, Any], label: str
) -> None:
    relative = str(expected["path"])
    raw = _run(["git", "show", f"{revision}:{relative}"], root, binary=True).stdout
    if len(raw) != expected.get("bytes") or _sha256_bytes(raw) != expected.get("sha256"):
        raise PublicationError(f"{label} differs in committed evidence")


def _commit_diff_paths(root: Path, parent: str, child: str) -> list[str]:
    result = _run(
        [
            "git",
            "diff",
            "--name-only",
            "--no-renames",
            "-z",
            parent,
            child,
        ],
        root,
        binary=True,
    )
    try:
        return sorted(item.decode("utf-8") for item in result.stdout.split(b"\0") if item)
    except UnicodeDecodeError as exc:
        raise PublicationError("publication commit contains a non-UTF-8 path") from exc


def _verify_git_inventory(
    root: Path,
    revision: str,
    inventory: Sequence[Mapping[str, Any]],
) -> None:
    if HEX40.fullmatch(revision) is None:
        raise PublicationError("corpus verification revision is not one exact Git OID")
    if not isinstance(inventory, (list, tuple)) or not inventory:
        raise PublicationError("corpus verification inventory is empty or malformed")
    expected: dict[str, dict[str, Any]] = {}
    roots: set[str] = set()
    relative_paths: list[str] = []
    for row in inventory:
        if not isinstance(row, Mapping) or set(row) != {
            "bytes", "path", "relative_path", "sha256"
        }:
            raise PublicationError("corpus verification inventory row is malformed")
        path = _safe_relative(str(row.get("path")), "committed corpus file").as_posix()
        relative = _safe_relative(
            str(row.get("relative_path")), "committed corpus relative file"
        ).as_posix()
        suffix = f"/{relative}"
        if not path.endswith(suffix) or path in expected:
            raise PublicationError("corpus verification path binding is duplicated or malformed")
        size = row.get("bytes")
        digest = str(row.get("sha256"))
        if not isinstance(size, int) or isinstance(size, bool) or size < 0 or HEX64.fullmatch(digest) is None:
            raise PublicationError("corpus verification size or digest is malformed")
        expected[path] = {"bytes": size, "sha256": digest}
        roots.add(path[:-len(suffix)])
        relative_paths.append(relative)
    if len(roots) != 1 or relative_paths != sorted(relative_paths) or len(set(relative_paths)) != len(relative_paths):
        raise PublicationError("corpus verification root/order census differs")
    corpus_root = next(iter(roots))
    listed = _run(
        [
            "git", "ls-tree", "-r", "-z", "--full-tree", "-l", revision,
            "--", corpus_root,
        ],
        root,
        binary=True,
    )
    tree: dict[str, dict[str, Any]] = {}
    for raw in listed.stdout.split(b"\0"):
        if not raw:
            continue
        metadata, separator, path_raw = raw.partition(b"\t")
        fields = metadata.split()
        if separator != b"\t" or len(fields) != 4:
            raise PublicationError("committed corpus tree entry is malformed")
        mode, kind, oid_raw, size_raw = fields
        try:
            path = path_raw.decode("utf-8", errors="strict")
            oid = oid_raw.decode("ascii", errors="strict")
            size = int(size_raw)
        except (UnicodeDecodeError, ValueError) as exc:
            raise PublicationError("committed corpus tree entry cannot be decoded") from exc
        path = _safe_relative(path, "committed corpus tree path").as_posix()
        if (
            path in tree
            or mode != b"100644"
            or kind != b"blob"
            or HEX40.fullmatch(oid) is None
            or size < 0
        ):
            raise PublicationError(f"committed corpus tree entry is not one regular blob: {path}")
        tree[path] = {"oid": oid, "size": size}
    if sorted(tree) != sorted(expected):
        raise PublicationError("committed corpus path census differs")

    groups: dict[str, dict[str, Any]] = {}
    for path, row in expected.items():
        entry = tree[path]
        if entry["size"] != row["bytes"]:
            raise PublicationError(f"committed corpus tree size differs: {path}")
        signature = (row["bytes"], row["sha256"])
        group = groups.setdefault(
            entry["oid"], {"signature": signature, "paths": [], "size": entry["size"]}
        )
        if group["signature"] != signature or group["size"] != entry["size"]:
            raise PublicationError("one committed blob maps to unequal expected evidence")
        group["paths"].append(path)

    process = subprocess.Popen(
        ["git", "cat-file", "--batch"],
        cwd=root,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    if process.stdin is None or process.stdout is None:
        process.kill()
        process.wait()
        raise PublicationError("Git corpus batch pipes are unavailable")
    try:
        for oid in sorted(groups):
            process.stdin.write(f"{oid}\n".encode("ascii"))
            process.stdin.flush()
            header = process.stdout.readline()
            parts = header.rstrip(b"\n").split(b" ")
            if len(parts) != 3 or parts[0] != oid.encode("ascii") or parts[1] != b"blob":
                raise PublicationError(f"committed corpus blob is absent: {oid}")
            try:
                size = int(parts[2])
            except ValueError as exc:
                raise PublicationError(f"committed corpus blob header is invalid: {oid}") from exc
            if size != groups[oid]["size"]:
                raise PublicationError(f"committed corpus blob size differs: {oid}")
            remaining = size
            digest = hashlib.sha256()
            while remaining:
                chunk = process.stdout.read(min(1024 * 1024, remaining))
                if not chunk:
                    raise PublicationError(f"committed corpus blob is truncated: {oid}")
                digest.update(chunk)
                remaining -= len(chunk)
            if process.stdout.read(1) != b"\n":
                raise PublicationError(f"committed corpus blob framing is invalid: {oid}")
            if digest.hexdigest() != groups[oid]["signature"][1]:
                raise PublicationError(
                    f"committed corpus blob differs: {groups[oid]['paths'][0]}"
                )
    except BaseException:
        process.kill()
        process.wait()
        raise
    finally:
        if process.poll() is None:
            process.stdin.close()
            process.stdout.close()
            returncode = process.wait()
        else:
            returncode = process.returncode
    if returncode != 0:
        raise PublicationError("Git corpus batch verification failed")


def _validate_publisher_manifest_at_evidence(
    worktree: Path,
    record: Mapping[str, Any],
) -> dict[str, Any]:
    evidence_commit = str(record.get("prepublication_commit"))
    artifact = record.get("sealed_manifest", {})
    if not isinstance(artifact, dict):
        raise PublicationError("RunReceipt has no publisher manifest artifact")
    raw = _run(
        ["git", "show", f"{evidence_commit}:{artifact.get('path')}"],
        worktree,
        binary=True,
    ).stdout
    if (
        len(raw) != artifact.get("bytes")
        or len(raw) > MAX_PUBLISHER_MANIFEST_BYTES
        or _sha256_bytes(raw) != artifact.get("sha256")
    ):
        raise PublicationError("publisher manifest artifact differs at evidence commit")
    try:
        manifest = work_objects.parse_json_bytes(raw, require_stable=True)
    except work_objects.WorkObjectError as exc:
        raise PublicationError(f"publisher manifest is not canonical: {exc}") from exc
    if not isinstance(manifest, dict) or set(manifest) != {
        "candidate",
        "command",
        "credit",
        "dependencies",
        "executor",
        "lease_claim",
        "operational_receipt",
        "protocol_seals",
        "result",
        "runtime",
        "schema",
        "state",
        "streams",
        "work",
    }:
        raise PublicationError("publisher manifest envelope differs")
    result = manifest.get("result", {})
    if not isinstance(result, dict) or set(result) != {
        "completion",
        "corpus_bytes",
        "corpus_file_count",
        "corpus_inventory",
        "corpus_merkle",
        "max_output_bytes",
        "output_directory",
        "primary",
        "source_manifest",
    }:
        raise PublicationError("publisher corpus manifest envelope differs")
    inventory = result.get("corpus_inventory")
    if not isinstance(inventory, list) or not 0 < len(inventory) <= MAX_CORPUS_FILES:
        raise PublicationError("publisher corpus inventory count is invalid")
    normalized: list[dict[str, Any]] = []
    output_directory = _safe_relative(
        str(result.get("output_directory")), "publisher output directory"
    )
    for row in inventory:
        if not isinstance(row, dict) or set(row) != {
            "bytes",
            "path",
            "relative_path",
            "sha256",
        }:
            raise PublicationError("publisher corpus inventory row is malformed")
        path = _safe_relative(str(row.get("path")), "publisher corpus file")
        relative = _safe_relative(str(row.get("relative_path")), "publisher corpus relative file")
        if path != output_directory / relative:
            raise PublicationError("publisher corpus path/relative path binding differs")
        if (
            not isinstance(row.get("bytes"), int)
            or row["bytes"] < 0
            or HEX64.fullmatch(str(row.get("sha256"))) is None
        ):
            raise PublicationError("publisher corpus inventory seal is malformed")
        normalized.append(dict(row))
    if normalized != sorted(normalized, key=lambda row: row["relative_path"]):
        raise PublicationError("publisher corpus inventory is not ordered")
    if len({row["path"] for row in normalized}) != len(normalized):
        raise PublicationError("publisher corpus inventory repeats a path")
    if (
        result.get("corpus_file_count") != len(normalized)
        or result.get("corpus_bytes") != sum(row["bytes"] for row in normalized)
        or result.get("corpus_merkle") != work_objects.merkle_binding(normalized)
        or not isinstance(result.get("max_output_bytes"), int)
        or not 0 < result["max_output_bytes"]
        or result["corpus_bytes"] > result["max_output_bytes"]
    ):
        raise PublicationError("publisher corpus aggregate seal differs")
    if (
        manifest.get("schema") != MANIFEST_SCHEMA
        or manifest.get("state") != "completed_corpus"
        or manifest.get("credit") is not False
        or manifest.get("work", {}).get("work_id") != record.get("work_id")
        or manifest.get("work", {}).get("work_spec_sha256")
        != record.get("work_spec_sha256")
        or manifest.get("candidate", {}).get("object_sha256")
        != record.get("candidate_sha256")
        or manifest.get("runtime", {}).get("execution_id")
        != record.get("execution", {}).get("execution_id")
        or manifest.get("executor") != record.get("executor")
    ):
        raise PublicationError("publisher manifest authority binding differs")
    runtime = manifest.get("runtime", {})
    source_commit = str(runtime.get("source_commit"))
    source_tree = str(runtime.get("source_tree"))
    run_id = str(runtime.get("execution_id"))
    if (
        HEX40.fullmatch(source_commit) is None
        or HEX40.fullmatch(source_tree) is None
        or _git(worktree, "rev-parse", f"{source_commit}^{{tree}}") != source_tree
    ):
        raise PublicationError("publisher manifest source commit/tree differs")
    expected_paths = sorted(
        {
            *(row["path"] for row in normalized),
            str(manifest["lease_claim"]["path"]),
            str(artifact["path"]),
            str(manifest["operational_receipt"]["path"]),
            *(str(row["path"]) for row in manifest["streams"].values()),
        }
    )
    parents = _git(
        worktree, "rev-list", "--parents", "-n", "1", evidence_commit
    ).split()
    if (
        len(parents) != 2
        or parents[1] != source_commit
        or _git(worktree, "show", "-s", "--format=%s", evidence_commit)
        != f"research: seal scientific corpus {record['work_id']} {run_id}"
        or _commit_diff_paths(worktree, source_commit, evidence_commit) != expected_paths
    ):
        raise PublicationError("publisher evidence commit lineage/path set differs")
    _verify_git_inventory(worktree, evidence_commit, normalized)
    return manifest


def _commit_evidence(
    *,
    worktree: Path,
    publication_dir: Path,
    spec: Mapping[str, Any],
    receipt: Mapping[str, Any],
    runtime_raw: bytes,
    stream_raw: Mapping[str, bytes],
    protocol: ProtocolResult,
    manifest: Mapping[str, Any],
    evidence_paths: Mapping[str, str],
    recover: bool,
) -> tuple[str, str, dict[str, Any]]:
    manifest_raw = _stable_bytes(manifest)
    if len(manifest_raw) > MAX_PUBLISHER_MANIFEST_BYTES:
        raise PublicationError("publisher manifest exceeds its fixed byte ceiling")
    manifest_artifact = {
        "bytes": len(manifest_raw),
        "media_type": "application/json",
        "path": evidence_paths["manifest"],
        "sha256": _sha256_bytes(manifest_raw),
    }
    copied_artifacts = [
        manifest_artifact,
        {
            "bytes": len(runtime_raw),
            "path": evidence_paths["runtime"],
            "sha256": _sha256_bytes(runtime_raw),
        },
        *(
            {
                "bytes": len(stream_raw[name]),
                "path": evidence_paths[name],
                "sha256": _sha256_bytes(stream_raw[name]),
            }
            for name in ("stdout", "stderr")
        ),
    ]
    source_commit = str(receipt.get("source_commit_after"))
    source_tree = str(receipt.get("source_tree_after"))
    if _git(worktree, "rev-parse", f"{source_commit}^{{tree}}") != source_tree:
        raise PublicationError("operational source commit/tree seal mismatch")
    journal_path = publication_dir / "10-evidence-committed.json"
    expected_subject = f"research: seal scientific corpus {spec['work_id']} {receipt['run_id']}"
    expected_paths = sorted(
        {
            *(row["path"] for row in protocol.corpus_inventory),
            protocol.lease_claim["path"],
            *evidence_paths.values(),
        }
    )
    roots = sorted(
        {
            protocol.output_directory,
            str(protocol.lease_claim["path"]),
            str(PurePosixPath(evidence_paths["manifest"]).parent),
        }
    )
    _paths_within_scope(expected_paths, list(spec.get("scope", {}).get("write_paths", [])))
    if journal_path.exists():
        journal = _read_closed_record(journal_path, "evidence commit journal")
        _validate_journal_record(
            journal, "evidence_committed", "evidence commit journal"
        )
        if (
            journal.get("manifest_sha256") != manifest_artifact["sha256"]
            or journal.get("work_id") != spec.get("work_id")
            or journal.get("run_id") != receipt.get("run_id")
        ):
            raise PublicationError("evidence recovery journal identity mismatch")
        evidence_commit = str(journal.get("evidence_commit"))
        evidence_tree = str(journal.get("evidence_tree"))
        if _git(worktree, "rev-parse", f"{evidence_commit}^{{tree}}") != evidence_tree:
            raise PublicationError("evidence recovery commit/tree mismatch")
        if _run(
            ["git", "merge-base", "--is-ancestor", evidence_commit, "HEAD"],
            worktree,
            check=False,
        ).returncode != 0:
            raise PublicationError("evidence recovery commit is not in execution ancestry")
        parents = _git(
            worktree, "rev-list", "--parents", "-n", "1", evidence_commit
        ).split()
        if (
            len(parents) != 2
            or parents[1] != source_commit
            or _git(worktree, "show", "-s", "--format=%s", evidence_commit)
            != expected_subject
            or _commit_diff_paths(worktree, source_commit, evidence_commit)
            != expected_paths
            or _git_path_census(worktree, evidence_commit, roots) != expected_paths
        ):
            raise PublicationError("journaled evidence commit lineage/path census differs")
        if _changed_paths(worktree):
            raise PublicationError("evidence recovery sees mutable or partial worktree state")
        _verify_git_inventory(worktree, evidence_commit, protocol.corpus_inventory)
        for artifact in [*copied_artifacts, protocol.lease_claim]:
            _verify_git_artifact(worktree, evidence_commit, artifact, "recovered evidence")
        return evidence_commit, evidence_tree, manifest_artifact

    current = _git(worktree, "rev-parse", "HEAD")
    subject = _git(worktree, "show", "-s", "--format=%s", "HEAD")
    if current != source_commit:
        parents = _git(worktree, "rev-list", "--parents", "-n", "1", current).split()
        if not recover or len(parents) != 2 or parents[1] != source_commit or subject != expected_subject:
            raise PublicationError("execution worktree advanced outside the publication transaction")
        if _git_path_census(worktree, current, roots) != expected_paths:
            raise PublicationError("recovered evidence commit path census differs")
        if _commit_diff_paths(worktree, source_commit, current) != expected_paths:
            raise PublicationError("recovered evidence commit changed an unexpected path")
        _verify_git_inventory(worktree, current, protocol.corpus_inventory)
        for artifact in [*copied_artifacts, protocol.lease_claim]:
            _verify_git_artifact(worktree, current, artifact, "recovered evidence")
        evidence_commit = current
        evidence_tree = _git(worktree, "rev-parse", "HEAD^{tree}")
    else:
        existing = _changed_paths(worktree)
        original_paths = sorted(
            {*(row["path"] for row in protocol.corpus_inventory), protocol.lease_claim["path"]}
        )
        if recover:
            if not set(original_paths) <= set(existing) or not set(existing) <= set(expected_paths):
                raise PublicationError("recovery sees partial or unrelated scientific output")
        elif existing != original_paths:
            raise PublicationError("scientific worktree contains partial or unrelated output")

        _publish_readonly(worktree, evidence_paths["runtime"], runtime_raw)
        for name in ("stdout", "stderr"):
            _publish_readonly(worktree, evidence_paths[name], stream_raw[name])
        _publish_readonly(worktree, evidence_paths["manifest"], manifest_raw)
        after_copy = _changed_paths(worktree)
        if after_copy != expected_paths:
            raise PublicationError("evidence assembly produced an unexpected worktree delta")
        # Git must have room for a second durable copy plus a bounded safety margin.
        durable_copy_bytes = (
            protocol.corpus_bytes
            + int(protocol.lease_claim["bytes"])
            + sum(len(value) for value in stream_raw.values())
            + len(runtime_raw)
            + len(manifest_raw)
        )
        margin = max(2 * 1024**3, durable_copy_bytes // 5)
        if min(
            shutil.disk_usage(worktree).free,
            shutil.disk_usage(_git_common_directory(worktree)).free,
        ) < durable_copy_bytes + margin:
            raise PublicationError(
                "insufficient free disk for content-addressed corpus promotion"
            )
        _run(["git", "add", "-A", "--", *roots], worktree)
        staged = _git(worktree, "diff", "--cached", "--name-only", "HEAD").splitlines()
        if staged != expected_paths:
            raise PublicationError("staged scientific evidence path census differs")
        # Re-hash every source file after staging; a same-UID mutation cannot hide
        # between the preflight inventory and the Git commit.
        if list(protocol.corpus_inventory) != _inventory_tree(
            _repo_path(worktree, protocol.output_directory, "scientific output"),
            protocol.output_directory,
        ):
            raise PublicationError("scientific corpus changed during Git staging")
        _assert_artifact(worktree, protocol.lease_claim, "lease claim after staging")
        _git_commit(worktree, expected_subject)
        evidence_commit = _git(worktree, "rev-parse", "HEAD")
        evidence_tree = _git(worktree, "rev-parse", "HEAD^{tree}")
        if _git_path_census(worktree, evidence_commit, roots) != expected_paths:
            raise PublicationError("committed scientific evidence path census differs")
        if _commit_diff_paths(worktree, source_commit, evidence_commit) != expected_paths:
            raise PublicationError("scientific evidence commit changed an unexpected path")
        _verify_git_inventory(worktree, evidence_commit, protocol.corpus_inventory)
        for artifact in [*copied_artifacts, protocol.lease_claim]:
            _verify_git_artifact(worktree, evidence_commit, artifact, "committed evidence")
        if _changed_paths(worktree):
            raise PublicationError("scientific evidence commit left a dirty worktree")

    journal_value = {
        "credit": False,
        "evidence_commit": evidence_commit,
        "evidence_tree": evidence_tree,
        "manifest_sha256": manifest_artifact["sha256"],
        "run_id": receipt["run_id"],
        "schema": JOURNAL_SCHEMA,
        "stage": "evidence_committed",
        "work_id": spec["work_id"],
    }
    _journal(journal_path, journal_value, recover=recover)
    return evidence_commit, evidence_tree, manifest_artifact


def _registered_inputs(
    worktree: Path, revision: str, spec: Mapping[str, Any]
) -> list[dict[str, Any]]:
    values: list[dict[str, Any]] = []
    for raw in spec.get("scope", {}).get("read_paths", []):
        relative = _safe_relative(str(raw), "registered input").as_posix()
        kind = _run(
            ["git", "cat-file", "-t", f"{revision}:{relative}"],
            worktree,
            check=False,
        )
        if kind.returncode != 0:
            raise PublicationError(f"registered input is absent at evidence commit: {relative}")
        if str(kind.stdout).strip() == "tree":
            continue
        if str(kind.stdout).strip() != "blob":
            raise PublicationError(f"registered input is not a Git blob/tree: {relative}")
        values.append(_git_blob_artifact(worktree, revision, relative))
    values.sort(key=lambda row: row["path"])
    if len(values) > 4096:
        raise PublicationError("registered input inventory exceeds RunReceipt schema ceiling")
    if [row["path"] for row in values] != sorted({row["path"] for row in values}):
        raise PublicationError("registered input inventory is not unique")
    return values


def _build_run_receipt(
    *,
    worktree: Path,
    spec: Mapping[str, Any],
    candidate: Mapping[str, Any],
    receipt: Mapping[str, Any],
    command: Mapping[str, Any],
    environment: Sequence[Mapping[str, Any]],
    streams: Mapping[str, Mapping[str, Any]],
    protocol: ProtocolResult,
    evidence_commit: str,
    evidence_tree: str,
    publisher_manifest: Mapping[str, Any],
    evidence_paths: Mapping[str, str],
) -> dict[str, Any]:
    evidence_artifacts = {
        name: _artifact(worktree, path)
        for name, path in evidence_paths.items()
        if name != "manifest"
    }
    outputs = [
        protocol.source_manifest,
        protocol.primary_result,
        protocol.completion,
        protocol.lease_claim,
        evidence_artifacts["runtime"],
        evidence_artifacts["stdout"],
        evidence_artifacts["stderr"],
    ]
    outputs = sorted({row["path"]: row for row in outputs}.values(), key=lambda row: row["path"])
    producer = candidate["producer"]
    record: dict[str, Any] = {
        "argv": list(command["argv"]),
        "candidate_sha256": candidate["object_sha256"],
        "custody_separation": {
            "actor_is_distinct": True,
            "candidate_producer_actor_id": producer["actor_id"],
            "candidate_producer_session_id": producer["session_id"],
            "session_is_distinct": True,
        },
        "cwd": command["cwd"],
        "display_id": spec["display_id"],
        "environment": list(environment),
        "execution": {
            "command_sha256": _sha256_bytes(_stable_bytes(command)),
            "completed_at": receipt["finished_at"],
            "environment_sha256": command["environment_sha256"],
            "execution_id": receipt["run_id"],
            "started_at": receipt["started_at"],
        },
        "executor": dict(receipt["executor"]),
        "exit": {"exit_code": 0, "signal": None, "timed_out": False},
        "inputs": _registered_inputs(worktree, evidence_commit, spec),
        "object_sha256": "",
        "object_type": "run_receipt",
        "outputs": outputs,
        "prepublication_commit": evidence_commit,
        "prepublication_tree": evidence_tree,
        "resources": dict(receipt["resources"]),
        "schema_version": 2,
        "sealed_manifest": dict(publisher_manifest),
        "stderr": dict(streams["stderr"]),
        "stdout": dict(streams["stdout"]),
        "work_id": spec["work_id"],
        "work_spec_generation": spec["generation"],
        "work_spec_sha256": spec["object_sha256"],
    }
    return work_objects.seal_object(record)


def _is_exact_receipt_submitted_projection(
    projection: Mapping[str, Any],
    spec: Mapping[str, Any],
) -> bool:
    required = spec.get("controls", {}).get("required_review_kinds", [])
    expected_blockers = sorted(
        f"missing_review:{kind}" for kind in required if kind == "result"
    )
    return (
        expected_blockers == ["missing_review:result"]
        and projection.get("stage") == "receipt_submitted"
        and projection.get("blockers") == expected_blockers
        and projection.get("next_role") == "result_reviewer"
        and projection.get("next_action") == "review_result"
    )


def _validate_receipt_commit(
    *,
    worktree: Path,
    spec: Mapping[str, Any],
    record: Mapping[str, Any],
    evidence_commit: str,
    commit: str,
) -> str:
    if HEX40.fullmatch(evidence_commit) is None or HEX40.fullmatch(commit) is None:
        raise PublicationError("RunReceipt recovery commit identity is malformed")
    if _git(worktree, "rev-parse", "HEAD") != commit:
        raise PublicationError("RunReceipt commit is not exact execution HEAD")
    parents = _git(worktree, "rev-list", "--parents", "-n", "1", commit).split()
    expected_subject = f"research: publish scientific RunReceipt {spec['work_id']}"
    relative = work_objects.object_relative_path(record).as_posix()
    if (
        len(parents) != 2
        or parents[1] != evidence_commit
        or _git(worktree, "show", "-s", "--format=%s", commit) != expected_subject
        or _commit_diff_paths(worktree, evidence_commit, commit) != [relative]
    ):
        raise PublicationError("RunReceipt commit is not one exact evidence child")
    raw = _stable_bytes(record)
    _verify_git_artifact(
        worktree,
        commit,
        {"bytes": len(raw), "path": relative, "sha256": _sha256_bytes(raw)},
        "RunReceipt",
    )
    work_objects.validate_record(worktree, dict(record))
    work_objects.validate_introductions(worktree, record)
    checked = work_objects.check_work(
        worktree,
        spec["work_id"],
        object_sha=record["object_sha256"],
        verify_git=True,
    )
    if (
        checked.get("verdict") != "PASS"
        or not _is_exact_receipt_submitted_projection(
            checked.get("projection", {}), spec
        )
    ):
        raise PublicationError("published RunReceipt did not refine to receipt_submitted")
    _validate_publisher_manifest_at_evidence(worktree, record)
    if _changed_paths(worktree):
        raise PublicationError("RunReceipt commit left a dirty execution worktree")
    return _git(worktree, "rev-parse", f"{commit}^{{tree}}")


def _commit_run_receipt(
    *,
    worktree: Path,
    publication_dir: Path,
    spec: Mapping[str, Any],
    record: Mapping[str, Any],
    evidence_commit: str,
    recover: bool,
) -> tuple[str, str]:
    relative = work_objects.object_relative_path(record).as_posix()
    raw = _stable_bytes(record)
    plan_value = {
        "credit": False,
        "evidence_commit": evidence_commit,
        "run_id": record["execution"]["execution_id"],
        "run_receipt_path": relative,
        "run_receipt_sha256": record["object_sha256"],
        "schema": JOURNAL_SCHEMA,
        "stage": "receipt_planned",
        "work_id": spec["work_id"],
    }
    plan_record = _journal(
        publication_dir / "15-receipt-plan.json", plan_value, recover=recover
    )
    _validate_journal_record(plan_record, "receipt_planned", "RunReceipt plan journal")
    committed_path = publication_dir / "20-receipt-committed.json"
    if committed_path.exists():
        journal = _read_closed_record(committed_path, "RunReceipt commit journal")
        _validate_journal_record(
            journal, "receipt_committed", "RunReceipt commit journal"
        )
        if (
            journal.get("run_receipt_sha256") != record["object_sha256"]
            or journal.get("run_id") != record["execution"]["execution_id"]
            or journal.get("work_id") != spec["work_id"]
        ):
            raise PublicationError("RunReceipt recovery journal identity mismatch")
        commit = str(journal["run_receipt_commit"])
        tree = str(journal["run_receipt_tree"])
        validated_tree = _validate_receipt_commit(
            worktree=worktree,
            spec=spec,
            record=record,
            evidence_commit=evidence_commit,
            commit=commit,
        )
        if validated_tree != tree:
            raise PublicationError("RunReceipt recovery commit/tree mismatch")
        return commit, tree

    current = _git(worktree, "rev-parse", "HEAD")
    subject = _git(worktree, "show", "-s", "--format=%s", "HEAD")
    expected_subject = f"research: publish scientific RunReceipt {spec['work_id']}"
    if current != evidence_commit:
        parents = _git(worktree, "rev-list", "--parents", "-n", "1", current).split()
        if not recover or len(parents) != 2 or parents[1] != evidence_commit or subject != expected_subject:
            raise PublicationError("execution worktree advanced before RunReceipt publication")
        _verify_git_artifact(
            worktree,
            current,
            {
                "bytes": len(raw),
                "path": relative,
                "sha256": _sha256_bytes(raw),
            },
            "RunReceipt",
        )
        commit = current
    else:
        destination = worktree / relative
        if destination.exists():
            if not recover or destination.read_bytes() != raw:
                raise PublicationError("RunReceipt destination already exists with unequal authority")
        else:
            published = work_objects.publish_object(worktree, record)
            if published.relative_to(worktree).as_posix() != relative:
                raise PublicationError("RunReceipt publisher returned a different object path")
            os.chmod(published, 0o444, follow_symlinks=False)
            descriptor = os.open(published, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
            try:
                os.fsync(descriptor)
            finally:
                os.close(descriptor)
        if _changed_paths(worktree) != [relative]:
            raise PublicationError("RunReceipt did not appear as the sole publication delta")
        _run(["git", "add", "--", relative], worktree)
        if _git(worktree, "diff", "--cached", "--name-only", "HEAD").splitlines() != [relative]:
            raise PublicationError("RunReceipt did not stage alone")
        _git_commit(worktree, expected_subject)
        commit = _git(worktree, "rev-parse", "HEAD")
    tree = _validate_receipt_commit(
        worktree=worktree,
        spec=spec,
        record=record,
        evidence_commit=evidence_commit,
        commit=commit,
    )
    journal_value = {
        "credit": False,
        "run_id": record["execution"]["execution_id"],
        "run_receipt_commit": commit,
        "run_receipt_sha256": record["object_sha256"],
        "run_receipt_tree": tree,
        "schema": JOURNAL_SCHEMA,
        "stage": "receipt_committed",
        "work_id": spec["work_id"],
    }
    committed_record = _journal(committed_path, journal_value, recover=recover)
    _validate_journal_record(
        committed_record, "receipt_committed", "RunReceipt commit journal"
    )
    return commit, tree


def publish_result(
    *,
    repo_root: Path,
    coord_home: Path,
    work_id: str,
    run_id: str,
    publisher_actor: str,
    recover: bool = False,
) -> dict[str, Any]:
    """Publish one exact completed corpus or preserve a credit-false incident.

    ``recover`` never changes identity or rolls back.  It only rolls forward the
    immutable run whose fence and journal already bind the same operational
    receipt bytes.
    """

    if (
        not isinstance(publisher_actor, str)
        or not publisher_actor.strip()
        or len(publisher_actor) > 128
    ):
        raise PublicationError("publisher actor must be a bounded nonempty identifier")
    # Publication is one custody boundary regardless of protocol.  Enter it
    # only through the same exact interpreter/runtime that executed the
    # numeric authority, before a fence or incident can be written.
    _load_authenticated_nursery_multiwell_v2_numpy()
    repo_root = repo_root.resolve(strict=True)
    run_dir = _run_directory(coord_home, work_id, run_id)
    fence: int | None = None
    runtime_file_sha256: str | None = None
    try:
        worktree, runtime_raw, located = _locate_worktree(run_dir, work_id, run_id)
        if _git_common_directory(repo_root) != _git_common_directory(worktree):
            raise PublicationError("operational worktree belongs to a different Git repository")
        _validate_linked_worktree_custody(repo_root, worktree, located)
        runtime_file_sha256 = _sha256_bytes(runtime_raw)
        publication_dir = _publication_directory(run_dir)
        fence = _acquire_fence(
            publication_dir,
            work_id=work_id,
            run_id=run_id,
            runtime_file_sha256=runtime_file_sha256,
            recover=recover,
        )
        if recover:
            recovered = _recover_after_receipt_plan(
                worktree=worktree,
                publication_dir=publication_dir,
                work_id=work_id,
                run_id=run_id,
                publisher_actor=publisher_actor,
                runtime_file_sha256=runtime_file_sha256,
            )
            if recovered is not None:
                return recovered
        records, _, spec, candidate = _load_governance(
            worktree, work_id, recover=recover
        )
        receipt, verified_raw, execution, streams, stream_raw = _validate_operational_receipt(
            run_dir, work_id, run_id, spec, candidate
        )
        if verified_raw != runtime_raw:
            raise PublicationError("operational receipt changed during validation")
        _validate_authority_snapshot(
            worktree,
            str(receipt["authority_commit"]),
            records,
            spec,
            candidate,
        )
        handoff = _validate_operational_source_seal(worktree, receipt)
        # Do not execute a protocol adapter while any mutable source lies in
        # the worktree.  The only admissible pre-publication deltas are the
        # registered output, claim, and receipt paths.
        _paths_within_scope(
            _changed_paths(worktree),
            list(spec.get("scope", {}).get("write_paths", [])),
        )
        protocol_id = _protocol_id(spec)
        protocol = _protocol_adapter(protocol_id)(
            worktree, spec, candidate, receipt, execution["command"]
        )
        _validate_handoff_dirty_paths(handoff, protocol)
        _require_git_sized_corpus(protocol)
        evidence_root = (
            PurePosixPath(RECEIPT_ROOT) / work_id / "scientific-results" / run_id
        )
        evidence_paths = {
            "manifest": (evidence_root / "publisher-manifest.json").as_posix(),
            "runtime": (evidence_root / "operational-receipt.json").as_posix(),
            "stderr": (evidence_root / "stderr.txt").as_posix(),
            "stdout": (evidence_root / "stdout.txt").as_posix(),
        }
        manifest = _evidence_manifest(
            spec=spec,
            candidate=candidate,
            receipt=receipt,
            runtime_file_sha256=runtime_file_sha256,
            runtime_file_bytes=len(runtime_raw),
            command=execution["command"],
            environment=execution["environment"],
            protocol=protocol,
            evidence_paths=evidence_paths,
        )
        manifest_sha256 = _sha256_bytes(_stable_bytes(manifest))
        intent = {
            "credit": False,
            "manifest_sha256": manifest_sha256,
            "publisher_actor": publisher_actor,
            "run_id": run_id,
            "runtime_receipt_file_sha256": runtime_file_sha256,
            "schema": JOURNAL_SCHEMA,
            "stage": "prepared",
            "work_id": work_id,
            "work_spec_sha256": spec["object_sha256"],
        }
        _journal(publication_dir / "00-prepared.json", intent, recover=recover)
        evidence_commit, evidence_tree, publisher_manifest = _commit_evidence(
            worktree=worktree,
            publication_dir=publication_dir,
            spec=spec,
            receipt=receipt,
            runtime_raw=runtime_raw,
            stream_raw=stream_raw,
            protocol=protocol,
            manifest=manifest,
            evidence_paths=evidence_paths,
            recover=recover,
        )
        record = _build_run_receipt(
            worktree=worktree,
            spec=spec,
            candidate=candidate,
            receipt=receipt,
            command=execution["command"],
            environment=execution["environment"],
            streams=streams,
            protocol=protocol,
            evidence_commit=evidence_commit,
            evidence_tree=evidence_tree,
            publisher_manifest=publisher_manifest,
            evidence_paths=evidence_paths,
        )
        work_objects.validate_record(worktree, record)
        receipt_commit, receipt_tree = _commit_run_receipt(
            worktree=worktree,
            publication_dir=publication_dir,
            spec=spec,
            record=record,
            evidence_commit=evidence_commit,
            recover=recover,
        )
        completed, result = _completed_publication_values(
            work_id=work_id,
            run_id=run_id,
            evidence_commit=evidence_commit,
            evidence_tree=evidence_tree,
            receipt_commit=receipt_commit,
            receipt_tree=receipt_tree,
            record=record,
        )
        _journal(publication_dir / "30-sealed.json", completed, recover=recover)
        return result
    except Exception as exc:
        if isinstance(exc, (KeyboardInterrupt, SystemExit)):
            raise
        reason = (
            str(exc).strip() or type(exc).__name__
            if isinstance(exc, Exception)
            else "unknown publication failure"
        )
        _record_incident(
            run_dir,
            work_id=work_id,
            run_id=run_id,
            reason=reason,
            runtime_file_sha256=runtime_file_sha256,
        )
        if isinstance(exc, PublicationError):
            raise
        raise PublicationError(reason) from exc
    finally:
        if fence is not None:
            try:
                fcntl.flock(fence, fcntl.LOCK_UN)
            finally:
                os.close(fence)


def recover_result(
    *,
    repo_root: Path,
    coord_home: Path,
    work_id: str,
    run_id: str,
    publisher_actor: str,
) -> dict[str, Any]:
    return publish_result(
        repo_root=repo_root,
        coord_home=coord_home,
        work_id=work_id,
        run_id=run_id,
        publisher_actor=publisher_actor,
        recover=True,
    )


__all__ = [
    "EP_V4_PROTOCOL_ID",
    "INCIDENT_SCHEMA",
    "MANIFEST_SCHEMA",
    "NURSERY_MULTIWELL_APPEND_RECALL_PROTOCOL_ID",
    "PROTOCOL_ADAPTERS",
    "ProtocolResult",
    "PublicationError",
    "publication_status",
    "publish_result",
    "recover_result",
]
