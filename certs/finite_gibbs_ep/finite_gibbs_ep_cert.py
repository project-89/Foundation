#!/usr/bin/env python3
"""Tolerance-checked executable reference for the finite-Gibbs EP theorem.

The spin and loss tables are emitted from the Lean definitions used by
``binaryFiniteTempEP``; adjacent convention labels are exported with them.  This
checker consumes that manifest, independently evaluates the resulting two-state Gibbs
formulas, compares them with a closed-form covariance oracle, and kills
estimator/update mutations.  The labels are checked declarations, not code generated
from the theorem.

This is still a floating reference, not a Rust conformance certificate: ``math.exp``
is platform libm, and agreement is tolerance checked.  Environment and hex-float
witnesses are emitted so that a run is inspectable rather than mystical.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path
import platform
import shutil
import subprocess
import sys
from typing import Callable, Iterable


PASS_TOKEN = "FINITE-GIBBS-REFERENCE-PASS"
PARAMETER_FD_STEP = 1.0e-6
PARAMETER_FD_TOLERANCE = 2.0e-9
CENTERED_TOLERANCE = 5.0e-6
CENTERED_RATIO_LOWER = 3.7
CENTERED_RATIO_UPPER = 4.3
LOSS_MONOTONICITY_TOLERANCE = 1.0e-15
EXPECTED_MANIFEST_KEYS = {
    "schema",
    "state_count",
    "energy_op",
    "weight_op",
    "nudge_op",
    "spin.0",
    "spin.1",
    "loss.0.0",
    "loss.0.1",
    "loss.1.0",
    "loss.1.1",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def require_close(actual: float, expected: float, tolerance: float, label: str) -> None:
    error = abs(actual - expected)
    require(
        error <= tolerance,
        f"{label}: |{actual:.17g} - {expected:.17g}| = {error:.3e} > {tolerance:.3e}",
    )


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def float_witness(value: float) -> dict[str, object]:
    return {"decimal": value, "hex": value.hex()}


@dataclass(frozen=True)
class ReferenceSpec:
    manifest: str
    manifest_sha256: str
    spins: tuple[float, float]
    loss_table: tuple[tuple[float, float], tuple[float, float]]
    source_sha256: dict[str, str]
    toolchain: dict[str, str]


@dataclass(frozen=True)
class Config:
    beta: float
    nudge: float
    learning_rate: float
    lower_bound: float
    upper_bound: float

    def validate(self) -> None:
        values = (
            self.beta,
            self.nudge,
            self.learning_rate,
            self.lower_bound,
            self.upper_bound,
        )
        require(all(math.isfinite(value) for value in values), "configuration must be finite")
        require(self.beta > 0.0, "inverse temperature must be positive")
        require(self.nudge > 0.0, "nudge must be positive")
        require(self.learning_rate > 0.0, "learning rate must be positive")
        require(self.lower_bound < self.upper_bound, "projection bounds must be ordered")


@dataclass(frozen=True)
class StepResult:
    output: float
    candidate: float
    clamped: bool


def load_lean_spec() -> ReferenceSpec:
    repo = Path(__file__).resolve().parents[2]
    lean_module = repo / "Foundation/Rung0_Substrate/FiniteGibbsEPReference.lean"
    emitter = repo / "certs/finite_gibbs_ep/EmitFiniteGibbsSpec.lean"
    sources = {
        "foundation_root": repo / "Foundation.lean",
        "lean_module": lean_module,
        "finite_temp_ep": repo / "Foundation/Rung0_Substrate/FiniteTempEP.lean",
        "lean_emitter": emitter,
        "python_checker": Path(__file__).resolve(),
        "lean_toolchain": repo / "lean-toolchain",
        "lake_manifest": repo / "lake-manifest.json",
        "lakefile": repo / "lakefile.toml",
    }

    def hash_sources() -> dict[str, str]:
        return {name: sha256_bytes(path.read_bytes()) for name, path in sources.items()}

    source_sha256_before = hash_sources()
    lake = shutil.which("lake")
    require(lake is not None, "lake executable is not on PATH")

    build = subprocess.run(
        [lake, "build", "Foundation.Rung0_Substrate.FiniteGibbsEPReference"],
        cwd=repo,
        capture_output=True,
        text=True,
        timeout=240,
        check=False,
    )
    require(build.returncode == 0, f"Lean reference build failed: {build.stderr[-2000:]}")
    emitted = subprocess.run(
        [lake, "env", "lean", "--run", str(emitter.relative_to(repo))],
        cwd=repo,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    require(emitted.returncode == 0, f"Lean manifest export failed: {emitted.stderr[-2000:]}")
    source_sha256_after = hash_sources()
    require(source_sha256_after == source_sha256_before,
            "reference sources changed during build/export")

    lake_version = subprocess.run(
        [lake, "--version"], cwd=repo, capture_output=True, text=True, timeout=30, check=False
    )
    lean_version = subprocess.run(
        [lake, "env", "lean", "--version"],
        cwd=repo,
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    require(lake_version.returncode == 0, "could not read Lake version")
    require(lean_version.returncode == 0, "could not read Lean version")
    manifest = emitted.stdout
    require(manifest.endswith("\n"), "Lean manifest must end with one newline")

    fields: dict[str, str] = {}
    for line in manifest.rstrip("\n").splitlines():
        require(line.count("=") >= 1, f"malformed Lean manifest line: {line!r}")
        key, value = line.split("=", 1)
        require(key not in fields, f"duplicate Lean manifest key: {key}")
        fields[key] = value
    require(set(fields) == EXPECTED_MANIFEST_KEYS, "Lean manifest key set drifted")
    require(fields["schema"] == "foundation.finite-gibbs-reference.v1", "schema drift")
    require(fields["state_count"] == "2", "carrier must be Fin 2")
    require(fields["energy_op"] == "coherence=parameter*spin", "energy operation drift")
    require(fields["weight_op"] == "weight=exp(beta*coherence)", "Gibbs weight drift")
    require(
        fields["nudge_op"] == "nudged_coherence=coherence-lambda*loss",
        "nudge operation drift",
    )

    spins = (float(int(fields["spin.0"])), float(int(fields["spin.1"])))
    loss_table = (
        (float(int(fields["loss.0.0"])), float(int(fields["loss.0.1"]))),
        (float(int(fields["loss.1.0"])), float(int(fields["loss.1.1"]))),
    )
    require(spins == (-1.0, 1.0), f"unexpected exported spin table: {spins}")
    require(loss_table == ((0.0, 1.0), (1.0, 0.0)),
            f"unexpected exported loss table: {loss_table}")

    return ReferenceSpec(
        manifest=manifest,
        manifest_sha256=sha256_bytes(manifest.encode("utf-8")),
        spins=spins,
        loss_table=loss_table,
        source_sha256=source_sha256_after,
        toolchain={
            "lake_path": str(Path(lake).resolve()),
            "lake_version": lake_version.stdout.strip(),
            "lean_version": lean_version.stdout.strip(),
        },
    )


def stable_expectation(beta: float, utilities: Iterable[float], observable: Iterable[float]) -> float:
    utility_values = tuple(utilities)
    observable_values = tuple(observable)
    require(len(utility_values) == 2, "the reference carrier must have exactly two states")
    require(len(observable_values) == 2, "observable must cover the two-state carrier")
    require(math.isfinite(beta), "inverse temperature must be finite")
    require(all(math.isfinite(value) for value in utility_values), "utilities must be finite")
    require(all(math.isfinite(value) for value in observable_values), "observable must be finite")
    shift = max(utility_values)
    weights = tuple(math.exp(beta * (utility - shift)) for utility in utility_values)
    partition = sum(weights)
    require(math.isfinite(partition) and partition > 0.0, "Gibbs partition must be positive")
    return sum(weight * value for weight, value in zip(weights, observable_values)) / partition


def losses(spec: ReferenceSpec, target: int) -> tuple[float, float]:
    require(target in (0, 1), "target must inhabit exported Fin 2")
    return spec.loss_table[target]


def utilities(spec: ReferenceSpec, parameter: float) -> tuple[float, float]:
    require(math.isfinite(parameter), "parameter must be finite")
    return tuple(parameter * spin for spin in spec.spins)  # type: ignore[return-value]


def expected_loss(spec: ReferenceSpec, beta: float, parameter: float, target: int) -> float:
    return stable_expectation(beta, utilities(spec, parameter), losses(spec, target))


def signed_spin_means(
    spec: ReferenceSpec,
    beta: float,
    parameter: float,
    target: int,
    nudge: float,
    *,
    loss_inside_energy: bool = True,
) -> tuple[float, float]:
    base = utilities(spec, parameter)
    task_loss = losses(spec, target)
    if loss_inside_energy:
        plus_utilities = tuple(value - nudge * loss for value, loss in zip(base, task_loss))
        minus_utilities = tuple(value + nudge * loss for value, loss in zip(base, task_loss))
    else:
        plus_utilities = base
        minus_utilities = base
    return (
        stable_expectation(beta, plus_utilities, spec.spins),
        stable_expectation(beta, minus_utilities, spec.spins),
    )


def estimator(
    spec: ReferenceSpec,
    beta: float,
    parameter: float,
    target: int,
    nudge: float,
    variant: str = "centered",
) -> float:
    require(math.isfinite(nudge) and nudge > 0.0, "nudge must be finite and positive")
    if variant == "outside_energy":
        mean_plus, mean_minus = signed_spin_means(
            spec, beta, parameter, target, nudge, loss_inside_energy=False
        )
        return (mean_minus - mean_plus) / (2.0 * nudge)

    mean_plus, mean_minus = signed_spin_means(spec, beta, parameter, target, nudge)
    if variant == "centered":
        return (mean_minus - mean_plus) / (2.0 * nudge)
    if variant == "swapped_sign":
        return (mean_plus - mean_minus) / (2.0 * nudge)
    if variant == "missing_two":
        return (mean_minus - mean_plus) / nudge
    if variant == "one_sided":
        free = stable_expectation(beta, utilities(spec, parameter), spec.spins)
        return (free - mean_plus) / nudge
    raise AssertionError(f"unknown estimator variant: {variant}")


def closed_form_covariance_gradient(
    spec: ReferenceSpec, beta: float, parameter: float, target: int
) -> float:
    """Independent identity for the exported ±1 spin and zero-one loss table."""

    require(math.isfinite(beta) and beta > 0.0, "oracle beta must be finite and positive")
    require(math.isfinite(parameter), "oracle parameter must be finite")
    require(target in (0, 1), "oracle target must inhabit Fin 2")
    target_spin = spec.spins[target]
    logit = 2.0 * beta * parameter
    if logit >= 0.0:
        exp_neg = math.exp(-logit)
        probability_plus = 1.0 / (1.0 + exp_neg)
    else:
        exp_pos = math.exp(logit)
        probability_plus = exp_pos / (1.0 + exp_pos)
    probability_target = probability_plus if target == 1 else 1.0 - probability_plus
    return -2.0 * beta * target_spin * probability_target * (1.0 - probability_target)


def parameter_finite_difference(
    spec: ReferenceSpec, beta: float, parameter: float, target: int, step: float
) -> float:
    require(math.isfinite(step) and step > 0.0, "finite-difference step must be finite and positive")
    return (
        expected_loss(spec, beta, parameter + step, target)
        - expected_loss(spec, beta, parameter - step, target)
    ) / (2.0 * step)


def apply_update(
    config: Config,
    parameter: float,
    gradient: float,
    *,
    direction: float = -1.0,
    variant: str = "projected",
) -> StepResult:
    config.validate()
    require(math.isfinite(parameter), "update parameter must be finite")
    require(math.isfinite(gradient), "update gradient must be finite")
    require(math.isfinite(direction) and direction in (-1.0, 1.0),
            "update direction must be finite and exactly -1 or +1")
    candidate = parameter + direction * config.learning_rate * gradient
    require(math.isfinite(candidate), "derived update candidate must be finite")
    if variant == "projected":
        output = max(config.lower_bound, min(config.upper_bound, candidate))
    elif variant == "unclamped":
        output = candidate
    else:
        raise AssertionError(f"unknown update variant: {variant}")
    return StepResult(output=output, candidate=candidate, clamped=(output != candidate))


def rejection_check(factory: Callable[[], None], label: str) -> None:
    try:
        factory()
    except (AssertionError, ValueError, OverflowError):
        return
    raise AssertionError(f"negative control was admitted: {label}")


def run_derivative_battery(spec: ReferenceSpec) -> dict[str, object]:
    fixtures = (
        (0.8, 0.37, 1),
        (0.8, -0.37, 0),
        (0.25, 0.0, 0),
        (1.2, 0.9, 1),
    )
    ladder = (0.1, 0.05, 0.025, 0.0125)
    fixture_records: list[dict[str, object]] = []

    for beta, parameter, target in fixtures:
        oracle = closed_form_covariance_gradient(spec, beta, parameter, target)
        require(abs(oracle) > 0.02, "each planted derivative must be nontrivial")
        parameter_fd = parameter_finite_difference(
            spec, beta, parameter, target, PARAMETER_FD_STEP
        )
        require_close(
            parameter_fd, oracle, PARAMETER_FD_TOLERANCE,
            "K finite difference vs covariance oracle",
        )

        centered = tuple(estimator(spec, beta, parameter, target, nudge) for nudge in ladder)
        centered_errors = tuple(abs(value - oracle) for value in centered)
        centered_ratios = tuple(
            centered_errors[index] / centered_errors[index + 1]
            for index in range(len(centered_errors) - 1)
        )
        require(
            all(later < earlier for earlier, later in zip(centered_errors, centered_errors[1:])),
            "centered-nudge error must shrink monotonically",
        )
        require(
            all(CENTERED_RATIO_LOWER < ratio < CENTERED_RATIO_UPPER
                for ratio in centered_ratios),
            f"centered contrast must show second-order convergence, got {centered_ratios}",
        )
        require_close(
            centered[-1], oracle, CENTERED_TOLERANCE,
            "tightest centered contrast vs oracle",
        )

        mean_plus, mean_minus = signed_spin_means(spec, beta, parameter, target, ladder[-1])
        fixture_records.append(
            {
                "beta": float_witness(beta),
                "parameter": float_witness(parameter),
                "target": target,
                "covariance_gradient": float_witness(oracle),
                "parameter_finite_difference": float_witness(parameter_fd),
                "tight_signed_means": {
                    "plus": float_witness(mean_plus),
                    "minus": float_witness(mean_minus),
                },
                "centered_estimates": [float_witness(value) for value in centered],
                "centered_errors": centered_errors,
                "centered_error_ratios": centered_ratios,
            }
        )

    mutant_variants = ("swapped_sign", "missing_two", "one_sided", "outside_energy")
    mutant_matrix: dict[str, list[dict[str, object]]] = {}
    for variant in mutant_variants:
        rows: list[dict[str, object]] = []
        cohort_rejected = False
        for beta, parameter, target in fixtures:
            oracle = closed_form_covariance_gradient(spec, beta, parameter, target)
            estimates = tuple(
                estimator(spec, beta, parameter, target, nudge, variant) for nudge in ladder
            )
            tight_error = abs(estimates[-1] - oracle)
            rejected = tight_error > CENTERED_TOLERANCE
            cohort_rejected = cohort_rejected or rejected
            rows.append(
                {
                    "beta": float_witness(beta),
                    "parameter": float_witness(parameter),
                    "target": target,
                    "oracle": float_witness(oracle),
                    "estimates": [float_witness(value) for value in estimates],
                    "tight_error": float_witness(tight_error),
                    "rejected_at_tight_tolerance": rejected,
                }
            )
        require(cohort_rejected, f"estimator mutant survived the complete cohort: {variant}")
        mutant_matrix[variant] = rows

    constant = (1.0, 1.0)
    base = utilities(spec, 0.37)
    constant_plus = stable_expectation(
        0.8, tuple(value - ladder[-1] * loss for value, loss in zip(base, constant)), spec.spins
    )
    constant_minus = stable_expectation(
        0.8, tuple(value + ladder[-1] * loss for value, loss in zip(base, constant)), spec.spins
    )
    require_close((constant_minus - constant_plus) / (2.0 * ladder[-1]), 0.0, 2.0e-14,
                  "constant-loss null")

    fixed_utilities = (-0.2, 0.4)
    zero_statistic = (0.0, 0.0)
    null_loss = losses(spec, 1)

    def parameter_independent_expected_loss(parameter: float) -> float:
        require(math.isfinite(parameter), "null probe parameter must be finite")
        return stable_expectation(0.8, fixed_utilities, null_loss)

    null_step = 1.0e-6
    null_parameter_fd = (
        parameter_independent_expected_loss(null_step)
        - parameter_independent_expected_loss(-null_step)
    ) / (2.0 * null_step)
    null_nudge = ladder[-1]
    null_plus_utilities = tuple(
        value - null_nudge * loss for value, loss in zip(fixed_utilities, null_loss)
    )
    null_minus_utilities = tuple(
        value + null_nudge * loss for value, loss in zip(fixed_utilities, null_loss)
    )
    null_local_contrast = (
        stable_expectation(0.8, null_minus_utilities, zero_statistic)
        - stable_expectation(0.8, null_plus_utilities, zero_statistic)
    ) / (2.0 * null_nudge)
    require_close(null_parameter_fd, 0.0, 0.0,
                  "parameter-independent expected-loss finite difference")
    require_close(null_local_contrast, 0.0, 0.0,
                  "zero local-statistic nudge contrast")
    false_spin_contrast = (
        stable_expectation(0.8, null_minus_utilities, spec.spins)
        - stable_expectation(0.8, null_plus_utilities, spec.spins)
    ) / (2.0 * null_nudge)
    require(abs(false_spin_contrast) > 0.05,
            "wrong-statistic null mutant was not detectably nonzero")

    return {
        "fixtures": fixture_records,
        "nudge_ladder": [float_witness(value) for value in ladder],
        "mutants_killed": list(mutant_variants),
        "mutant_fixture_matrix": mutant_matrix,
        "acceptance": {
            "parameter_fd_step": float_witness(PARAMETER_FD_STEP),
            "parameter_fd_tolerance": float_witness(PARAMETER_FD_TOLERANCE),
            "centered_tolerance": float_witness(CENTERED_TOLERANCE),
            "centered_ratio_interval": [CENTERED_RATIO_LOWER, CENTERED_RATIO_UPPER],
            "mutant_rule": "each variant evaluated on all fixtures; cohort rejected if any tight fixture fails",
        },
        "nulls": {
            "constant_loss": "zero contrast",
            "parameter_independent_energy": {
                "expected_loss_finite_difference": float_witness(null_parameter_fd),
                "zero_local_statistic_contrast": float_witness(null_local_contrast),
                "wrong_spin_statistic_mutant": float_witness(false_spin_contrast),
            },
        },
    }


def run_streaming_battery(spec: ReferenceSpec) -> dict[str, object]:
    config = Config(beta=0.8, nudge=0.025, learning_rate=0.35, lower_bound=-2.0, upper_bound=2.0)
    config.validate()
    stream = (1,) * 12 + (0,) * 12 + (1,) * 12

    def run(direction: float) -> tuple[list[dict[str, object]], list[float], list[float]]:
        parameter = 0.0
        trace: list[dict[str, object]] = []
        before_losses: list[float] = []
        after_losses: list[float] = []
        for index, target in enumerate(stream):
            before_parameter = parameter
            before = expected_loss(spec, config.beta, parameter, target)
            gradient = estimator(spec, config.beta, parameter, target, config.nudge)
            result = apply_update(config, parameter, gradient, direction=direction)
            parameter = result.output
            after = expected_loss(spec, config.beta, parameter, target)
            require(config.lower_bound <= parameter <= config.upper_bound,
                    f"projected write {index} escaped its bounds")
            before_losses.append(before)
            after_losses.append(after)
            trace.append(
                {
                    "index": index,
                    "target": target,
                    "parameter_before": float_witness(before_parameter),
                    "gradient": float_witness(gradient),
                    "candidate": float_witness(result.candidate),
                    "parameter_after": float_witness(parameter),
                    "clamped": result.clamped,
                    "loss_before": float_witness(before),
                    "loss_after": float_witness(after),
                }
            )
        return trace, before_losses, after_losses

    trace, before, after = run(-1.0)
    require(all(post <= pre + LOSS_MONOTONICITY_TOLERANCE for pre, post in zip(before, after)),
            "each correct projected write must be non-increasing for its current target")
    block_improvements = []
    for start in (0, 12, 24):
        improvement = before[start] - after[start + 11]
        block_improvements.append(improvement)
        require(improvement > 0.20, f"stream block at {start} did not adapt enough: {improvement}")

    mutant_trace, mutant_before, mutant_after = run(1.0)
    mutant_increases = sum(post > pre + 1.0e-12 for pre, post in zip(mutant_before, mutant_after))
    require(mutant_increases == len(stream),
            f"ascent mutant should increase every current loss, got {mutant_increases}/{len(stream)}")

    upper_projected = apply_update(config, 1.9, -10.0)
    lower_projected = apply_update(config, -1.9, 10.0)
    upper_unclamped = apply_update(config, 1.9, -10.0, variant="unclamped")
    lower_unclamped = apply_update(config, -1.9, 10.0, variant="unclamped")
    require(upper_projected.output == config.upper_bound and upper_projected.clamped,
            "upper-rail projection fixture did not clamp")
    require(lower_projected.output == config.lower_bound and lower_projected.clamped,
            "lower-rail projection fixture did not clamp")
    require(upper_unclamped.output > config.upper_bound and lower_unclamped.output < config.lower_bound,
            "unclamped update mutant unexpectedly stayed within both rails")

    rejection_check(lambda: Config(0.0, 0.025, 0.35, -2.0, 2.0).validate(), "zero beta")
    rejection_check(lambda: Config(-0.8, 0.025, 0.35, -2.0, 2.0).validate(), "negative beta")
    rejection_check(lambda: Config(0.8, 0.0, 0.35, -2.0, 2.0).validate(), "zero nudge")
    rejection_check(lambda: Config(0.8, math.inf, 0.35, -2.0, 2.0).validate(), "infinite nudge")
    rejection_check(lambda: Config(0.8, 0.025, 0.0, -2.0, 2.0).validate(), "zero rate")
    rejection_check(lambda: Config(0.8, 0.025, -0.35, -2.0, 2.0).validate(), "negative rate")
    rejection_check(lambda: Config(math.nan, 0.025, 0.35, -2.0, 2.0).validate(), "NaN beta")
    rejection_check(lambda: Config(0.8, 0.025, 0.35, 2.0, 2.0).validate(), "equal bounds")
    rejection_check(lambda: Config(0.8, 0.025, 0.35, 2.0, -2.0).validate(), "reversed bounds")
    rejection_check(lambda: Config(0.8, 0.025, 0.35, -math.inf, 2.0).validate(), "infinite bound")
    rejection_check(lambda: apply_update(config, math.nan, 0.0), "nonfinite parameter")
    rejection_check(lambda: apply_update(config, 0.0, math.inf), "nonfinite gradient")
    rejection_check(lambda: apply_update(config, 0.0, 1.0, direction=math.nan), "NaN direction")
    rejection_check(lambda: apply_update(config, 0.0, 1.0, direction=math.inf), "infinite direction")
    overflow_config = Config(0.8, 0.025, 1.0e308, -2.0, 2.0)
    rejection_check(lambda: apply_update(overflow_config, 0.0, 1.0e308),
                    "finite-input candidate overflow")

    def step_witness(result: StepResult) -> dict[str, object]:
        return {
            "candidate": float_witness(result.candidate),
            "output": float_witness(result.output),
            "clamped": result.clamped,
        }

    return {
        "fixed_stream": list(stream),
        "runtime_arm_count": 1,
        "development_selection": "unrecorded",
        "config": {
            "beta": float_witness(config.beta),
            "nudge": float_witness(config.nudge),
            "learning_rate": float_witness(config.learning_rate),
            "lower_bound": float_witness(config.lower_bound),
            "upper_bound": float_witness(config.upper_bound),
        },
        "acceptance": {
            "loss_monotonicity_tolerance": float_witness(LOSS_MONOTONICITY_TOLERANCE),
            "minimum_block_improvement": float_witness(0.20),
            "ascent_increase_tolerance": float_witness(1.0e-12),
        },
        "block_improvements": [float_witness(value) for value in block_improvements],
        "correct_trace": trace,
        "ascent_mutant_trace": mutant_trace,
        "rail_controls": {
            "upper_projected": step_witness(upper_projected),
            "lower_projected": step_witness(lower_projected),
            "upper_unclamped_mutant": step_witness(upper_unclamped),
            "lower_unclamped_mutant": step_witness(lower_unclamped),
        },
        "scope": "repeated bounded online adaptation; not continual-retention or capacity evidence",
    }


def main() -> int:
    try:
        spec = load_lean_spec()
        derivative = run_derivative_battery(spec)
        streaming = run_streaming_battery(spec)
    except (AssertionError, OSError, subprocess.SubprocessError, ValueError, OverflowError) as error:
        print(json.dumps({"token": "FINITE-GIBBS-REFERENCE-FAIL", "error": str(error)}, sort_keys=True))
        return 1

    print(
        json.dumps(
            {
                "token": PASS_TOKEN,
                "contract": "Lean-exported two-state carrier; tolerance-checked floating Gibbs mirror",
                "lean_manifest": {
                    "sha256": spec.manifest_sha256,
                    "text": spec.manifest,
                    "source_sha256": spec.source_sha256,
                },
                "environment": {
                    "python": sys.version,
                    "platform": platform.platform(),
                    "float_mantissa_bits": sys.float_info.mant_dig,
                    "lean_lake": spec.toolchain,
                },
                "derivative": derivative,
                "streaming": streaming,
                "excluded": [
                    "exact-real numeric evaluation",
                    "Rust deterministic-settle conformance",
                    "continual retention",
                    "language competence",
                    "living mind",
                ],
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
