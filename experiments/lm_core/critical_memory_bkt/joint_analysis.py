#!/usr/bin/env python3
"""Deterministic original-scale analysis for the joint BKT experiment.

The module deliberately uses only the Python standard library.  It keeps signed
observations signed, never log-transforms the response, and exposes every
model's original-scale generalized-least-squares receipt.  The official runner
owns execution authorization and seed custody; this module accepts an explicit
RNG object only for already-authorized bootstrap work and has no CLI.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Callable, Iterable, Mapping, Sequence


class AnalysisError(ValueError):
    """The frozen analysis cannot produce a valid receipt."""


def _finite(values: Iterable[float], label: str) -> list[float]:
    result = [float(value) for value in values]
    if not result or not all(math.isfinite(value) for value in result):
        raise AnalysisError(f"{label} must be a nonempty finite sequence")
    return result


def mean(values: Sequence[float]) -> float:
    if not values:
        raise AnalysisError("mean of an empty sequence")
    return math.fsum(values) / len(values)


def variance(values: Sequence[float], *, ddof: int = 1) -> float:
    if len(values) <= ddof:
        raise AnalysisError("insufficient values for variance")
    center = mean(values)
    return math.fsum((value - center) ** 2 for value in values) / (len(values) - ddof)


def quantile(values: Sequence[float], probability: float) -> float:
    ordered = sorted(_finite(values, "quantile values"))
    if not 0.0 <= probability <= 1.0:
        raise AnalysisError("quantile probability is outside [0,1]")
    position = probability * (len(ordered) - 1)
    lower = int(math.floor(position))
    upper = int(math.ceil(position))
    if lower == upper:
        return ordered[lower]
    weight = position - lower
    return (1.0 - weight) * ordered[lower] + weight * ordered[upper]


def wrap_phase(value: float) -> float:
    """Map one binary64 phase to the frozen half-open interval [-pi, pi)."""
    wrapped = ((float(value) + math.pi) % math.tau) - math.pi
    if not math.isfinite(wrapped):
        raise AnalysisError("nonfinite wrapped phase")
    return wrapped


def _require_frame(frame: Sequence[float], L: int) -> None:
    if type(L) is not int or L < 2 or len(frame) != L * L:
        raise AnalysisError("phase frame does not match the square lattice")
    if not all(math.isfinite(float(value)) for value in frame):
        raise AnalysisError("phase frame contains a nonfinite value")


def frame_observables(frame: Sequence[float], L: int) -> dict[str, float]:
    """Compute same-frame energy, vortex, response moments, and global order."""
    _require_frame(frame, L)
    n = L * L
    energy_sum = 0.0
    cos_x = 0.0
    sin_x = 0.0
    cos_y = 0.0
    sin_y = 0.0
    order_real = 0.0
    order_imag = 0.0
    vorticity = 0.0

    for y in range(L):
        yp = (y + 1) % L
        for x in range(L):
            xp = (x + 1) % L
            index = y * L + x
            theta = float(frame[index])
            dx = wrap_phase(float(frame[y * L + xp]) - theta)
            dy = wrap_phase(float(frame[yp * L + x]) - theta)
            cdx = math.cos(dx)
            cdy = math.cos(dy)
            sdx = math.sin(dx)
            sdy = math.sin(dy)
            energy_sum -= cdx + cdy
            cos_x += cdx
            sin_x += sdx
            cos_y += cdy
            sin_y += sdy
            order_real += math.cos(theta)
            order_imag += math.sin(theta)

            # Counter-clockwise wrapped circulation of the elementary plaquette.
            a = theta
            b = float(frame[y * L + xp])
            c = float(frame[yp * L + xp])
            d = float(frame[yp * L + x])
            circulation = (
                wrap_phase(b - a)
                + wrap_phase(c - b)
                + wrap_phase(d - c)
                + wrap_phase(a - d)
            )
            vorticity += abs(round(circulation / math.tau))

    order_real /= n
    order_imag /= n
    return {
        "energy": energy_sum / n,
        "vortex_density": vorticity / n,
        "helicity_cos_x": cos_x / n,
        "helicity_sin_x": sin_x,
        "helicity_cos_y": cos_y / n,
        "helicity_sin_y": sin_y,
        "global_order_real": order_real,
        "global_order_imag": order_imag,
        "magnetization_magnitude": math.hypot(order_real, order_imag),
    }


def helicity_from_moments(
    records: Sequence[Mapping[str, float]], L: int, beta: float
) -> float:
    """Time-ensemble helicity modulus averaged across the two lattice axes."""
    if not records:
        raise AnalysisError("helicity requires at least one frame")
    n = L * L
    x_cos = mean([float(record["helicity_cos_x"]) for record in records])
    y_cos = mean([float(record["helicity_cos_y"]) for record in records])
    x_sin = [float(record["helicity_sin_x"]) for record in records]
    y_sin = [float(record["helicity_sin_y"]) for record in records]
    x_fluctuation = mean([value * value for value in x_sin]) - mean(x_sin) ** 2
    y_fluctuation = mean([value * value for value in y_sin]) - mean(y_sin) ** 2
    result = 0.5 * (x_cos + y_cos) - beta * 0.5 * (x_fluctuation + y_fluctuation) / n
    if not math.isfinite(result):
        raise AnalysisError("nonfinite helicity")
    return result


def helicity_stationarity_contribution(
    record: Mapping[str, float], L: int, beta: float
) -> float:
    """Per-frame stiffness contribution used only for stationarity diagnostics.

    Its mean contains the bond-cosine and current-fluctuation terms.  The
    centered ensemble correction remains the responsibility of
    :func:`helicity_from_moments` for the reported helicity value.
    """
    n = L * L
    value = 0.5 * (
        float(record["helicity_cos_x"]) + float(record["helicity_cos_y"])
    ) - beta * 0.5 * (
        float(record["helicity_sin_x"]) ** 2
        + float(record["helicity_sin_y"]) ** 2
    ) / n
    if not math.isfinite(value):
        raise AnalysisError("nonfinite helicity stationarity contribution")
    return value


def helicity_stationarity_series(
    records: Sequence[Mapping[str, float]], L: int, beta: float
) -> list[float]:
    """Return centered per-frame stiffness contributions.

    The series mean is exactly :func:`helicity_from_moments`: both current
    components are centered by their full-record means before squaring.  This
    keeps the stationarity gate on the same physical observable as the final
    helicity receipt instead of on a bond-cosine proxy or an uncentered
    current moment.
    """
    if not records:
        raise AnalysisError("helicity stationarity requires at least one frame")
    n = L * L
    x_center = mean([float(record["helicity_sin_x"]) for record in records])
    y_center = mean([float(record["helicity_sin_y"]) for record in records])
    result = [
        0.5 * (
            float(record["helicity_cos_x"])
            + float(record["helicity_cos_y"])
        )
        - beta
        * 0.5
        * (
            (float(record["helicity_sin_x"]) - x_center) ** 2
            + (float(record["helicity_sin_y"]) - y_center) ** 2
        )
        / n
        for record in records
    ]
    if not all(math.isfinite(value) for value in result):
        raise AnalysisError("nonfinite centered helicity stationarity series")
    return result


def spatial_frame_contribution(
    frame: Sequence[float], L: int, max_r: int | None = None
) -> list[float]:
    """Signed spatial correlation vector for one production frame.

    Keeping this per-frame sufficient statistic lets a moving-block bootstrap
    resample the original physical frames and average already-computed signed
    contributions.  It is exactly equivalent to recomputing every cosine on
    every bootstrap replicate, but removes that otherwise catastrophic
    replicate multiplier.
    """
    _require_frame(frame, L)
    stop = L // 4 if max_r is None else max_r
    if type(stop) is not int or stop < 1 or stop > L // 2:
        raise AnalysisError("invalid spatial maximum distance")
    denominator = 2 * L * L
    values: list[float] = []
    for r in range(1, stop + 1):
        total = 0.0
        for y in range(L):
            yr = (y + r) % L
            row = y * L
            row_r = yr * L
            for x in range(L):
                xr = (x + r) % L
                theta = float(frame[row + x])
                total += math.cos(theta - float(frame[row + xr]))
                total += math.cos(theta - float(frame[row_r + x]))
        values.append(total / denominator)
    return values


def spatial_correlation_from_contributions(
    contributions: Sequence[Sequence[float]],
    L: int,
    *,
    resample_indices: Sequence[int] | None = None,
) -> dict[str, list[float]]:
    """Average per-frame signed spatial vectors, optionally by block indices."""
    if not contributions:
        raise AnalysisError("spatial contribution matrix is empty")
    width = L // 4
    rows = [list(_finite(row, "spatial frame contribution")) for row in contributions]
    if any(len(row) != width for row in rows):
        raise AnalysisError("spatial contribution matrix has an invalid width")
    sampled = (
        rows
        if resample_indices is None
        else [rows[index % len(rows)] for index in resample_indices]
    )
    if not sampled:
        raise AnalysisError("spatial contribution resample is empty")
    values = [mean([row[index] for row in sampled]) for index in range(width)]
    return {
        "r": [float(r) for r in range(1, width + 1)],
        "torus_chord": [
            (L / math.pi) * math.sin(math.pi * r / L)
            for r in range(1, width + 1)
        ],
        "signed_G": values,
    }


def spatial_correlation(
    frames: Sequence[Sequence[float]], L: int, max_r: int | None = None
) -> dict[str, list[float]]:
    """Signed torus correlation averaged over frames, sites, and both axes."""
    if not frames:
        raise AnalysisError("spatial correlation requires frames")
    for frame in frames:
        _require_frame(frame, L)
    stop = L // 4 if max_r is None else max_r
    if type(stop) is not int or stop < 1 or stop > L // 2:
        raise AnalysisError("invalid spatial maximum distance")
    contributions = [spatial_frame_contribution(frame, L, stop) for frame in frames]
    values = [
        mean([row[index] for row in contributions]) for index in range(stop)
    ]
    chords = [
        (L / math.pi) * math.sin(math.pi * r / L)
        for r in range(1, stop + 1)
    ]
    return {
        "r": [float(r) for r in range(1, stop + 1)],
        "torus_chord": chords,
        "signed_G": values,
    }


def _frame_gauge(frame: Sequence[float]) -> tuple[float, float]:
    real = math.fsum(math.cos(float(theta)) for theta in frame) / len(frame)
    imag = math.fsum(math.sin(float(theta)) for theta in frame) / len(frame)
    return math.atan2(imag, real), math.hypot(real, imag)


def temporal_origin_contributions(
    frames: Sequence[Sequence[float]],
    L: int,
    *,
    lags: Sequence[int],
    r_gauge_min: float = 0.1,
) -> dict[int, list[float | None]]:
    """Return true-endpoint per-origin contributions at explicit lags."""
    if len(frames) < 3:
        raise AnalysisError("temporal correlation requires at least three frames")
    for frame in frames:
        _require_frame(frame, L)
    lag_values = list(lags)
    if (
        not lag_values
        or any(type(lag) is not int for lag in lag_values)
        or lag_values != sorted(set(lag_values))
        or lag_values[0] < 0
        or lag_values[-1] >= len(frames)
    ):
        raise AnalysisError("temporal lags must be sorted unique in-record integers")
    gauges = [_frame_gauge(frame) for frame in frames]
    result: dict[int, list[float | None]] = {}
    n = L * L
    for lag in lag_values:
        values: list[float | None] = []
        for start in range(0, len(frames) - lag):
            phi0, rho0 = gauges[start]
            phi1, rho1 = gauges[start + lag]
            if rho0 < r_gauge_min or rho1 < r_gauge_min:
                values.append(None)
                continue
            first = frames[start]
            second = frames[start + lag]
            total = math.fsum(
                math.cos(
                    (float(second[index]) - phi1) - (float(first[index]) - phi0)
                )
                for index in range(n)
            )
            values.append(total / n)
        result[lag] = values
    return result


def temporal_correlation_from_contributions(
    contributions: Mapping[int, Sequence[float | None]],
    lags: Sequence[int],
    *,
    resample_indices: Sequence[int] | None = None,
    resample_block_starts: Sequence[int] | None = None,
    resample_reference_length: int | None = None,
    resample_block_length: int | None = None,
) -> dict[str, list[float | int | None]]:
    """Average per-origin contributions, optionally by moving-block indices."""
    if resample_indices is not None and resample_block_starts is not None:
        raise AnalysisError("temporal resampling accepts indices or block starts, not both")
    if resample_block_starts is not None and (
        type(resample_reference_length) is not int
        or type(resample_block_length) is not int
        or resample_reference_length <= 0
        or resample_block_length <= 0
    ):
        raise AnalysisError("temporal block-start resampling metadata is invalid")
    signed: list[float | None] = []
    valid_origins: list[int] = []
    site_counts: list[int] = []
    for lag in lags:
        raw = list(contributions[lag])
        if resample_block_starts is not None:
            indices = moving_block_indices_from_reference_starts(
                len(raw),
                int(resample_block_length),
                reference_length=int(resample_reference_length),
                reference_starts=resample_block_starts,
            )
            sampled = [raw[index] for index in indices]
        elif resample_indices is not None:
            sampled = [raw[index % len(raw)] for index in resample_indices[:len(raw)]]
        else:
            sampled = raw
        valid = [float(value) for value in sampled if value is not None]
        signed.append(mean(valid) if valid else None)
        valid_origins.append(len(valid))
        site_counts.append(len(valid))
    return {
        "lag_samples": list(lags),
        "signed_C": signed,
        "gauge_valid_origins": valid_origins,
        "site_pair_counts": site_counts,
    }


def temporal_correlation(
    frames: Sequence[Sequence[float]],
    L: int,
    *,
    max_lag: int | None = None,
    lags: Sequence[int] | None = None,
    r_gauge_min: float = 0.1,
) -> dict[str, list[float | int | None]]:
    """Signed, gauge-adjusted correlation at a dense or explicit lag grid."""
    if lags is not None and max_lag is not None:
        raise AnalysisError("temporal correlation accepts max_lag or lags, not both")
    if lags is None:
        stop = len(frames) // 4 if max_lag is None else max_lag
        if type(stop) is not int or stop < 1 or stop >= len(frames):
            raise AnalysisError("invalid temporal maximum lag")
        lag_values = list(range(stop + 1))
    else:
        lag_values = list(lags)
    contributions = temporal_origin_contributions(
        frames, L, lags=lag_values, r_gauge_min=r_gauge_min
    )
    result = temporal_correlation_from_contributions(contributions, lag_values)
    result["site_pair_counts"] = [
        int(count) * L * L for count in result["gauge_valid_origins"]
    ]
    return result


def _linear_slope(values: Sequence[float]) -> float:
    n = len(values)
    center_x = (n - 1) / 2.0
    center_y = mean(values)
    numerator = math.fsum((index - center_x) * (value - center_y) for index, value in enumerate(values))
    denominator = math.fsum((index - center_x) ** 2 for index in range(n))
    return numerator / denominator if denominator else 0.0


def integrated_autocorrelation_time(values: Sequence[float]) -> float:
    """Initial-positive-sequence estimate with no cap replacement."""
    series = _finite(values, "autocorrelation series")
    if len(series) < 4:
        raise AnalysisError("autocorrelation estimate needs four observations")
    center = mean(series)
    denominator = math.fsum((value - center) ** 2 for value in series)
    if denominator <= 0.0:
        return 0.5
    tau = 0.5
    previous = None
    for lag in range(1, len(series) // 2 + 1):
        covariance = math.fsum(
            (series[index] - center) * (series[index + lag] - center)
            for index in range(len(series) - lag)
        )
        rho = covariance / denominator
        if previous is not None and previous + rho <= 0.0:
            break
        tau += rho
        previous = rho
    return max(0.5, tau)


def trajectory_stationarity(
    diagnostics: Mapping[str, Sequence[float]], *, blocks: int = 4,
    sample_stride: int = 1,
) -> dict[str, Any]:
    """Frozen split-half, drift, and bulk-ESS diagnostics for one trajectory."""
    if blocks != 4:
        raise AnalysisError("the successor freezes exactly four stationarity blocks")
    if type(sample_stride) is not int or sample_stride <= 0:
        raise AnalysisError("stationarity sample stride must be a positive integer")
    receipts: dict[str, Any] = {}
    passed = True
    for name, raw in diagnostics.items():
        values = _finite(raw, f"diagnostic {name}")
        if len(values) % blocks != 0 or len(values) < 16:
            raise AnalysisError(f"diagnostic {name} cannot be split into four equal blocks")
        half = len(values) // 2
        sd = math.sqrt(max(variance(values), 0.0))
        scale = sd if sd > 0.0 else 1.0
        split = abs(mean(values[:half]) - mean(values[half:])) / scale
        drift = abs(_linear_slope(values) * (len(values) - 1)) / scale
        tau_samples = integrated_autocorrelation_time(values)
        tau_steps = tau_samples * sample_stride
        ess = len(values) / (2.0 * tau_samples)
        block_size = len(values) // blocks
        block_means = [mean(values[index * block_size:(index + 1) * block_size]) for index in range(blocks)]
        metric_pass = split <= 0.25 and drift <= 0.1 and ess >= 400.0
        passed = passed and metric_pass
        receipts[name] = {
            "split_half_standardized_difference": split,
            "absolute_drift_over_record_in_sd": drift,
            "tau_int": tau_steps,
            "tau_int_units": "Euler-Maruyama integration steps",
            "tau_int_sample_units": tau_samples,
            "bulk_ess": ess,
            "block_means": block_means,
            "passed_local_thresholds": metric_pass,
        }
    return {"blocks": blocks, "diagnostics": receipts, "passed": passed}


def rank_normalized_rhat(chains: Sequence[Sequence[float]]) -> float:
    """Deterministic rank-normalized split-Rhat for equal-length chains."""
    if len(chains) < 2:
        raise AnalysisError("Rhat requires at least two chains")
    lengths = {len(chain) for chain in chains}
    if len(lengths) != 1 or next(iter(lengths)) < 8:
        raise AnalysisError("Rhat chains must be equal and have at least eight draws")
    split: list[list[float]] = []
    for chain in chains:
        values = _finite(chain, "Rhat chain")
        half = len(values) // 2
        split.extend([values[:half], values[-half:]])
    flat = [(value, chain_index, draw_index) for chain_index, chain in enumerate(split) for draw_index, value in enumerate(chain)]
    ordered = sorted(flat, key=lambda item: (item[0], item[1], item[2]))
    ranks: dict[tuple[int, int], float] = {}
    cursor = 0
    while cursor < len(ordered):
        stop = cursor + 1
        while stop < len(ordered) and ordered[stop][0] == ordered[cursor][0]:
            stop += 1
        average_rank = 0.5 * (cursor + 1 + stop)
        for _, chain_index, draw_index in ordered[cursor:stop]:
            ranks[(chain_index, draw_index)] = average_rank
        cursor = stop
    total = len(ordered)
    # Acklam's inverse-normal approximation.
    normalized = [
        [_normal_ppf((ranks[(chain_index, draw_index)] - 0.375) / (total + 0.25)) for draw_index in range(len(chain))]
        for chain_index, chain in enumerate(split)
    ]
    m = len(normalized)
    n = len(normalized[0])
    chain_means = [mean(chain) for chain in normalized]
    within = mean([variance(chain) for chain in normalized])
    between = n * variance(chain_means)
    if within == 0.0:
        return 1.0 if between == 0.0 else math.inf
    var_hat = ((n - 1.0) / n) * within + between / n
    return math.sqrt(var_hat / within)


def _normal_ppf(probability: float) -> float:
    if not 0.0 < probability < 1.0:
        raise AnalysisError("normal quantile probability outside (0,1)")
    a = (-39.69683028665376, 220.9460984245205, -275.9285104469687, 138.3577518672690, -30.66479806614716, 2.506628277459239)
    b = (-54.47609879822406, 161.5858368580409, -155.6989798598866, 66.80131188771972, -13.28068155288572)
    c = (-0.007784894002430293, -0.3223964580411365, -2.400758277161838, -2.549732539343734, 4.374664141464968, 2.938163982698783)
    d = (0.007784695709041462, 0.3224671290700398, 2.445134137142996, 3.754408661907416)
    low = 0.02425
    if probability < low:
        q = math.sqrt(-2.0 * math.log(probability))
        return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1.0)
    if probability > 1.0 - low:
        q = math.sqrt(-2.0 * math.log(1.0 - probability))
        return -(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1.0)
    q = probability - 0.5
    r = q * q
    return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q / (((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1.0)


def covariance_matrix(replicates: Sequence[Sequence[float]]) -> list[list[float]]:
    if len(replicates) < 2:
        raise AnalysisError("covariance requires at least two replicates")
    width = len(replicates[0])
    if width == 0 or any(len(row) != width for row in replicates):
        raise AnalysisError("covariance replicates have inconsistent width")
    columns = [[float(row[index]) for row in replicates] for index in range(width)]
    centers = [mean(column) for column in columns]
    scale = len(replicates) - 1
    covariance = [
        [
            math.fsum((row[i] - centers[i]) * (row[j] - centers[j]) for row in replicates) / scale
            for j in range(width)
        ]
        for i in range(width)
    ]
    trace = math.fsum(covariance[index][index] for index in range(width))
    regularizer = 1e-8 * (trace / width)
    if not math.isfinite(regularizer) or regularizer <= 0.0:
        raise AnalysisError("covariance regularizer is nonpositive")
    for index in range(width):
        covariance[index][index] += regularizer
    _cholesky(covariance)
    return covariance


def _cholesky(matrix: Sequence[Sequence[float]]) -> list[list[float]]:
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix):
        raise AnalysisError("covariance must be square")
    lower = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            residual = float(matrix[i][j]) - math.fsum(lower[i][k] * lower[j][k] for k in range(j))
            if i == j:
                if not math.isfinite(residual) or residual <= 0.0:
                    raise AnalysisError("regularized covariance is not positive definite")
                lower[i][j] = math.sqrt(residual)
            else:
                lower[i][j] = residual / lower[j][j]
    return lower


def _gls_quadratic(residual: Sequence[float], covariance: Sequence[Sequence[float]]) -> float:
    return _gls_quadratic_from_lower(residual, _cholesky(covariance))


def _gls_quadratic_from_lower(
    residual: Sequence[float], lower: Sequence[Sequence[float]]
) -> float:
    solved: list[float] = []
    for i, value in enumerate(residual):
        solved.append((value - math.fsum(lower[i][j] * solved[j] for j in range(i))) / lower[i][i])
    return math.fsum(value * value for value in solved)


@dataclass(frozen=True)
class ModelSpec:
    name: str
    parameter_names: tuple[str, ...]
    bounds: tuple[tuple[float, float], ...]
    starts: tuple[tuple[float, ...], ...]
    predict: Callable[[float, Sequence[float]], float]


def _spatial_models(scale_x: float, scale_y: float) -> tuple[ModelSpec, ...]:
    amp = max(1e-6, abs(scale_y))
    extent = max(1.0, scale_x)
    return (
        ModelSpec("POWER", ("A", "eta"), ((-4*amp, 4*amp), (0.001, 2.0)), ((amp, 0.25), (scale_y, 0.1), (scale_y, 0.5)), lambda x,p: p[0]*x**(-p[1])),
        ModelSpec("EXPONENTIAL", ("B", "xi"), ((-4*amp, 4*amp), (0.05, 20*extent)), ((scale_y, extent), (amp, 4*extent)), lambda x,p: p[0]*math.exp(-x/p[1])),
        ModelSpec("STRETCHED_EXPONENTIAL", ("B", "xi", "gamma"), ((-4*amp,4*amp),(0.05,20*extent),(0.1,3.0)), ((scale_y,extent,0.5),(scale_y,extent,1.5)), lambda x,p: p[0]*math.exp(-(x/p[1])**p[2])),
        ModelSpec(
            "POWER_WITH_CUTOFF", ("A","eta","kappa"),
            ((-4*amp,4*amp),(0.001,2.0),(0.0,10.0/extent)),
            (
                (scale_y,0.25,0.0), (scale_y,0.1,0.0),
                (scale_y,0.25,0.08/extent),
                (scale_y,0.25,0.16/extent),
                (scale_y,0.25,0.5/extent),
            ),
            lambda x,p: p[0]*x**(-p[1])*math.exp(-p[2]*x),
        ),
        ModelSpec("EXPONENTIAL_WITH_OFFSET", ("B","xi","c"), ((-4*amp,4*amp),(0.05,20*extent),(-2*amp,2*amp)), ((scale_y,extent,0.0),(scale_y,4*extent,0.0)), lambda x,p: p[0]*math.exp(-x/p[1])+p[2]),
        ModelSpec(
            "POWER_WITH_OFFSET",
            ("A", "eta", "c"),
            ((-4*amp,4*amp),(0.001,2.0),(-2*amp,2*amp)),
            (
                (scale_y,0.25,0.0), (scale_y,0.1,0.0),
                (scale_y-0.1*amp,0.25,0.1*amp),
                (scale_y+0.1*amp,0.25,-0.1*amp),
                (scale_y-0.5*amp,0.25,0.5*amp),
                (scale_y+0.5*amp,0.25,-0.5*amp),
            ),
            lambda x,p: p[0]*x**(-p[1])+p[2],
        ),
    )


def _temporal_models(scale_x: float, scale_y: float) -> tuple[ModelSpec, ...]:
    amp = max(1e-6, abs(scale_y))
    extent = max(1.0, scale_x)
    return (
        ModelSpec("POWER", ("A","t0","alpha"), ((-4*amp,4*amp),(0.05,20*extent),(0.001,3.0)), ((scale_y,1.0,0.25),(scale_y,extent/4,0.75)), lambda x,p: p[0]*(1.0+x/p[1])**(-p[2])),
        ModelSpec("EXPONENTIAL", ("B","tau"), ((-4*amp,4*amp),(0.05,20*extent)), ((scale_y,extent/3),(scale_y,extent)), lambda x,p: p[0]*math.exp(-x/p[1])),
        ModelSpec("STRETCHED_EXPONENTIAL", ("B","tau","gamma"), ((-4*amp,4*amp),(0.05,20*extent),(0.1,3.0)), ((scale_y,extent/3,0.5),(scale_y,extent,1.5)), lambda x,p: p[0]*math.exp(-(x/p[1])**p[2])),
        ModelSpec(
            "POWER_WITH_CUTOFF", ("A","t0","alpha","kappa"),
            ((-4*amp,4*amp),(0.05,20*extent),(0.001,3.0),(0.0,10.0/extent)),
            (
                (scale_y,1.0,0.25,0.0),
                (scale_y,extent/4,0.75,0.0),
                (scale_y,1.0,0.25,0.08/extent),
                (scale_y,1.0,0.25,0.16/extent),
            ),
            lambda x,p: p[0]*(1.0+x/p[1])**(-p[2])*math.exp(-p[3]*x),
        ),
        ModelSpec("DAMPED_COSINE", ("B","tau","omega","phase"), ((-4*amp,4*amp),(0.05,20*extent),(0.0,math.pi),(-math.pi,math.pi)), ((scale_y,extent,0.1,0.0),(scale_y,extent/3,0.5,0.0)), lambda x,p: p[0]*math.exp(-x/p[1])*math.cos(p[2]*x+p[3])),
    )


def _fit_one(
    model: ModelSpec,
    x: Sequence[float],
    y: Sequence[float],
    covariance: Sequence[Sequence[float]],
) -> dict[str, Any]:
    if model.name == "POWER_WITH_OFFSET":
        return _fit_spatial_power_with_offset(model, x, y, covariance)
    lower = _cholesky(covariance)

    def objective(parameters: Sequence[float]) -> float:
        try:
            prediction = [model.predict(value, parameters) for value in x]
            if not all(math.isfinite(value) for value in prediction):
                return math.inf
            return _gls_quadratic_from_lower(
                [actual - fitted for actual, fitted in zip(y, prediction)], lower
            )
        except (AnalysisError, ArithmeticError, OverflowError, ValueError):
            return math.inf

    best_parameters: list[float] | None = None
    best_score = math.inf
    for raw_start in model.starts:
        parameters = [min(high, max(low, value)) for value, (low, high) in zip(raw_start, model.bounds)]
        score = objective(parameters)
        steps = [(high - low) / 4.0 for low, high in model.bounds]
        for _ in range(120):
            improved = False
            for index, (low, high) in enumerate(model.bounds):
                for direction in (-1.0, 1.0):
                    candidate = list(parameters)
                    candidate[index] = min(high, max(low, candidate[index] + direction * steps[index]))
                    candidate_score = objective(candidate)
                    if candidate_score + 1e-13 < score:
                        parameters, score, improved = candidate, candidate_score, True
            if not improved:
                steps = [step * 0.5 for step in steps]
            if max(steps) < 1e-10:
                break
        if score < best_score:
            best_parameters, best_score = parameters, score
    if best_parameters is None or not math.isfinite(best_score):
        return {"model": model.name, "converged": False, "reason": "nonfinite-objective"}
    n = len(x)
    k = len(best_parameters)
    if n <= k + 1:
        return {"model": model.name, "converged": False, "reason": "aicc-undefined"}
    aicc = best_score + 2*k + 2*k*(k+1)/(n-k-1)
    return {
        "model": model.name,
        "converged": True,
        "parameters": dict(zip(model.parameter_names, best_parameters)),
        "gls_chi_square": best_score,
        "n": n,
        "k": k,
        "aicc": aicc,
    }


def _fit_spatial_power_with_offset(
    model: ModelSpec,
    x: Sequence[float],
    y: Sequence[float],
    covariance: Sequence[Sequence[float]],
) -> dict[str, Any]:
    """Profile the exact nested offset model with GLS-linear A and c."""
    lower = _cholesky(covariance)

    def whiten(values: Sequence[float]) -> list[float]:
        solved: list[float] = []
        for i, value in enumerate(values):
            solved.append((value-math.fsum(lower[i][j]*solved[j] for j in range(i)))/lower[i][i])
        return solved

    wy = whiten(y)
    wone = whiten([1.0]*len(x))
    one_one = math.fsum(value*value for value in wone)
    one_y = math.fsum(a*b for a,b in zip(wone,wy))

    def profiled(eta: float) -> tuple[float, float, float]:
        wf = whiten([value**(-eta) for value in x])
        ff = math.fsum(value*value for value in wf)
        fone = math.fsum(a*b for a,b in zip(wf,wone))
        fy = math.fsum(a*b for a,b in zip(wf,wy))
        determinant = ff*one_one-fone*fone
        if determinant <= 0.0 or not math.isfinite(determinant):
            return math.inf, 0.0, 0.0
        amplitude = (fy*one_one-one_y*fone)/determinant
        offset = (one_y*ff-fy*fone)/determinant
        amplitude = min(model.bounds[0][1], max(model.bounds[0][0], amplitude))
        offset = min(model.bounds[2][1], max(model.bounds[2][0], offset))
        residual = [actual-(amplitude*value**(-eta)+offset) for actual,value in zip(y,x)]
        return _gls_quadratic_from_lower(residual, lower), amplitude, offset

    low, high = model.bounds[1]
    grid = [low+(high-low)*index/128 for index in range(129)]
    best_eta = min(grid, key=lambda eta: profiled(eta)[0])
    spacing = (high-low)/128
    left = max(low,best_eta-spacing)
    right = min(high,best_eta+spacing)
    golden = (math.sqrt(5.0)-1.0)/2.0
    a = right-golden*(right-left)
    b = left+golden*(right-left)
    fa = profiled(a)[0]
    fb = profiled(b)[0]
    for _ in range(80):
        if fa <= fb:
            right,b,fb = b,a,fa
            a = right-golden*(right-left)
            fa = profiled(a)[0]
        else:
            left,a,fa = a,b,fb
            b = left+golden*(right-left)
            fb = profiled(b)[0]
    eta = 0.5*(left+right)
    score, amplitude, offset = profiled(eta)
    n = len(x)
    k = 3
    if not math.isfinite(score) or n <= k+1:
        return {"model": model.name, "converged": False, "reason": "profile-fit-failed"}
    return {
        "model": model.name,
        "converged": True,
        "parameters": {"A": amplitude, "eta": eta, "c": offset},
        "gls_chi_square": score,
        "n": n,
        "k": k,
        "aicc": score+2*k+2*k*(k+1)/(n-k-1),
    }


def compare_models(
    x_values: Sequence[float],
    y_values: Sequence[float],
    covariance: Sequence[Sequence[float]],
    *,
    channel: str,
) -> dict[str, Any]:
    """Fit every frozen family to the same signed data and covariance matrix."""
    x = _finite(x_values, "fit x")
    y = _finite(y_values, "fit y")
    if len(x) != len(y) or len(covariance) != len(x):
        raise AnalysisError("fit arrays and covariance have incompatible dimensions")
    models = _spatial_models(max(x), y[0]) if channel == "spatial" else _temporal_models(max(x), y[0]) if channel == "temporal" else None
    if models is None:
        raise AnalysisError("unknown model-comparison channel")
    receipts = [_fit_one(model, x, y, covariance) for model in models]
    converged = [receipt for receipt in receipts if receipt["converged"]]
    if not converged:
        raise AnalysisError("no competing model converged")
    winner = min(converged, key=lambda receipt: (receipt["aicc"], receipt["model"]))
    power = next((receipt for receipt in receipts if receipt["model"] == "POWER"), None)
    deltas = {
        receipt["model"]: receipt["aicc"] - winner["aicc"]
        for receipt in converged
    }
    power_margin = min(
        (receipt["aicc"] - power["aicc"] for receipt in converged if receipt["model"] != "POWER"),
        default=-math.inf,
    ) if power and power["converged"] else -math.inf
    nonnested_names = (
        {"EXPONENTIAL", "STRETCHED_EXPONENTIAL", "EXPONENTIAL_WITH_OFFSET"}
        if channel == "spatial"
        else {"EXPONENTIAL", "STRETCHED_EXPONENTIAL", "DAMPED_COSINE"}
    )
    nonnested_margin = min(
        (
            receipt["aicc"] - power["aicc"]
            for receipt in converged
            if receipt["model"] in nonnested_names
        ),
        default=-math.inf,
    ) if power and power["converged"] else -math.inf
    nonnested_all_converged = all(
        any(receipt["model"] == name and receipt["converged"] for receipt in receipts)
        for name in nonnested_names
    )
    nested_offset = next(
        (receipt for receipt in receipts if receipt["model"] == "POWER_WITH_OFFSET"),
        None,
    )
    nested_cutoff = next(
        (receipt for receipt in receipts if receipt["model"] == "POWER_WITH_CUTOFF"),
        None,
    )
    return {
        "channel": channel,
        "original_scale": True,
        "shared_covariance": True,
        "models": receipts,
        "winner": winner["model"],
        "delta_aicc_from_winner": deltas,
        "power_margin_against_best_alternative": power_margin,
        "power_margin_against_best_nonnested_alternative": nonnested_margin,
        "nonnested_models_all_converged": nonnested_all_converged,
        "nested_power_with_offset": nested_offset,
        "nested_power_with_cutoff": nested_cutoff,
    }


def fit_named_model(
    x_values: Sequence[float],
    y_values: Sequence[float],
    covariance: Sequence[Sequence[float]],
    *,
    channel: str,
    model_name: str,
) -> dict[str, Any]:
    """Fit one frozen family, primarily for paired bootstrap replay."""
    x = _finite(x_values, "fit x")
    y = _finite(y_values, "fit y")
    if len(x) != len(y) or len(covariance) != len(x):
        raise AnalysisError("fit arrays and covariance have incompatible dimensions")
    models = _spatial_models(max(x), y[0]) if channel == "spatial" else _temporal_models(max(x), y[0]) if channel == "temporal" else None
    if models is None:
        raise AnalysisError("unknown fit channel")
    model = next((candidate for candidate in models if candidate.name == model_name), None)
    if model is None:
        raise AnalysisError("unknown frozen model family")
    return _fit_one(model, x, y, covariance)


def nested_offset_equivalence_receipt(offset_samples: Sequence[float]) -> dict[str, Any]:
    """Prospective V3 equivalence gate for the exactly nested spatial offset."""
    samples = _finite(offset_samples, "nested offset samples")
    lower = quantile(samples, 0.05)
    upper = quantile(samples, 0.95)
    return {
        "model": "POWER_WITH_OFFSET",
        "exact_nesting_point": "c=0",
        "replicates": len(samples),
        "paired_bootstrap_ci_level": 0.9,
        "offset_estimate": mean(samples),
        "offset_ci": [lower, upper],
        "offset_equivalence_margin_abs": 0.03,
        "maximum_offset_ci_width": 0.04,
        "passed": lower >= -0.03 and upper <= 0.03 and upper-lower <= 0.04,
    }


def nested_cutoff_equivalence_receipt(
    kappa_samples: Sequence[float], *, window_max: float, channel: str
) -> dict[str, Any]:
    """V3 one-sided equivalence gate for the zero-cutoff boundary."""
    kappas = _finite(kappa_samples, "nested cutoff samples")
    if not math.isfinite(window_max) or window_max <= 0.0:
        raise AnalysisError("cutoff equivalence window maximum must be positive")
    if any(value < 0.0 for value in kappas):
        raise AnalysisError("cutoff kappa must remain on its nonnegative boundary domain")
    effects = [value*window_max for value in kappas]
    lower = quantile(effects, 0.05)
    upper = quantile(effects, 0.95)
    return {
        "model": "POWER_WITH_CUTOFF",
        "channel": channel,
        "parameterization": "kappa=1/cutoff_scale",
        "exact_nesting_point": "kappa=0",
        "equivalence_coordinate": "end-window attenuation",
        "replicates": len(effects),
        "paired_bootstrap_ci_level": 0.9,
        "attenuation_estimate": mean(effects),
        "attenuation_ci": [lower, upper],
        "maximum_equivalent_attenuation": 0.03,
        "maximum_attenuation_ci_width": 0.04,
        "passed": lower >= 0.0 and upper <= 0.03 and upper-lower <= 0.04,
    }


def moving_block_indices(length: int, block_length: int, rng: Any) -> list[int]:
    starts = moving_block_starts(length, block_length, rng)
    return moving_block_indices_from_reference_starts(
        length,
        block_length,
        reference_length=length,
        reference_starts=starts,
    )


def moving_block_starts(length: int, block_length: int, rng: Any) -> list[int]:
    if length <= 0 or block_length <= 0 or block_length > length:
        raise AnalysisError("invalid moving-block dimensions")
    count = math.ceil(length / block_length)
    return [rng.randbelow(length) for _ in range(count)]


def moving_block_indices_from_reference_starts(
    length: int,
    block_length: int,
    *,
    reference_length: int,
    reference_starts: Sequence[int],
) -> list[int]:
    """Map shared normalized starts to one lag's true origin domain."""
    if (
        type(length) is not int or type(block_length) is not int
        or type(reference_length) is not int
        or length <= 0 or block_length <= 0 or block_length > length
        or reference_length < length
        or not reference_starts
        or any(
            type(start) is not int or start < 0 or start >= reference_length
            for start in reference_starts
        )
    ):
        raise AnalysisError("invalid referenced moving-block plan")
    blocks_needed = math.ceil(length / block_length)
    if len(reference_starts) < blocks_needed:
        raise AnalysisError("moving-block plan has too few shared starts")
    result: list[int] = []
    for reference_start in reference_starts[:blocks_needed]:
        start = (reference_start * length) // reference_length
        for offset in range(block_length):
            result.append((start + offset) % length)
            if len(result) == length:
                return result
    return result


def crossing_interval(
    lags: Sequence[float], signed_correlation: Sequence[float], level: float
) -> dict[str, Any]:
    x = _finite(lags, "crossing lags")
    y = _finite(signed_correlation, "crossing correlation")
    if len(x) != len(y) or any(x[index] >= x[index + 1] for index in range(len(x)-1)):
        raise AnalysisError("crossing series has invalid abscissa")
    target = level * y[0]
    for index in range(len(y) - 1):
        if y[index] >= target and y[index + 1] <= target:
            if y[index] == y[index + 1]:
                estimate = 0.5 * (x[index] + x[index + 1])
            else:
                weight = (y[index] - target) / (y[index] - y[index + 1])
                estimate = x[index] + weight * (x[index + 1] - x[index])
            return {
                "kind": "interval",
                "lower": x[index],
                "upper": x[index + 1],
                "estimate": estimate,
            }
    return {"kind": "right-censored", "lower": x[-1], "upper": None, "estimate": None}


def fit_shared_dynamic_exponent(
    by_level: Mapping[str, Sequence[Mapping[str, float | str | None]]]
) -> dict[str, Any]:
    """Fit the frozen joint lognormal interval/right-censored likelihood."""
    levels = sorted(by_level)
    if not levels:
        raise AnalysisError("shared-z fit has no crossing levels")
    observations: dict[str, list[tuple[float, str, float, float | None]]] = {}
    for level in levels:
        rows: list[tuple[float, str, float, float | None]] = []
        for item in by_level[level]:
            L = float(item["L"])
            kind = str(item["kind"])
            lower = float(item["lower"])
            if (
                not math.isfinite(L) or L <= 0.0
                or not math.isfinite(lower) or lower < 0.0
                or kind not in {"interval", "right-censored"}
            ):
                raise AnalysisError("shared-z censoring row is invalid")
            if kind == "interval":
                upper = float(item["upper"])
                estimate = float(item["estimate"])
                if (
                    not math.isfinite(upper) or not math.isfinite(estimate)
                    or upper <= lower or not lower <= estimate <= upper
                ):
                    raise AnalysisError("shared-z interval bounds are invalid")
                rows.append((
                    math.log(L), kind,
                    math.log(lower) if lower > 0.0 else -math.inf,
                    math.log(upper),
                ))
            else:
                if (
                    lower <= 0.0
                    or item.get("upper") is not None
                    or item.get("estimate") is not None
                ):
                    raise AnalysisError("right-censored shared-z row gained a point value")
                rows.append((math.log(L), kind, math.log(lower), None))
        if len(rows) < 4:
            raise AnalysisError("shared-z fit needs four sizes per level")
        observations[level] = rows

    midpoint_rows: list[tuple[float, float, str]] = []
    for level, rows in observations.items():
        for x, kind, lower, upper in rows:
            if kind == "interval" and upper is not None:
                representative = (
                    0.5 * (lower + upper)
                    if math.isfinite(lower)
                    else upper - math.log(2.0)
                )
                midpoint_rows.append((x, representative, level))
    if not midpoint_rows:
        raise AnalysisError("shared-z likelihood needs interval information")
    centered: list[tuple[float, float]] = []
    for level in levels:
        local = [(x, y) for x, y, key in midpoint_rows if key == level]
        if local:
            xbar = mean([row[0] for row in local])
            ybar = mean([row[1] for row in local])
            centered.extend((x - xbar, y - ybar) for x, y in local)
    denominator = math.fsum(x * x for x, _ in centered)
    z_initial = (
        math.fsum(x * y for x, y in centered) / denominator
        if denominator > 0.0 else 2.0
    )
    z_initial = min(6.0, max(0.25, z_initial))

    def log_normal_cdf(value: float) -> float:
        probability = 0.5 * math.erfc(-value / math.sqrt(2.0))
        if probability > 0.0:
            return math.log(probability)
        # erfc underflow is outside the expected frozen fit envelope, but a
        # leading normal-tail expansion keeps the objective fail-finite there.
        if value >= 0.0:
            return 0.0
        magnitude = -value
        return (
            -0.5 * magnitude * magnitude
            - math.log(magnitude)
            - 0.5 * math.log(2.0 * math.pi)
        )

    def log_interval_probability(lower_z: float, upper_z: float) -> float:
        if not lower_z < upper_z:
            return -math.inf
        log_upper = log_normal_cdf(upper_z)
        log_lower = log_normal_cdf(lower_z)
        difference = log_lower - log_upper
        if difference >= 0.0:
            return -math.inf
        return log_upper + math.log(-math.expm1(difference))

    def objective(parameters: Sequence[float]) -> float:
        z = parameters[0]
        sigma = math.exp(parameters[1])
        intercepts = dict(zip(levels, parameters[2:]))
        total = 0.0
        for level, rows in observations.items():
            intercept = intercepts[level]
            for x, kind, lower, upper in rows:
                center = intercept + z * x
                if kind == "interval":
                    assert upper is not None
                    log_probability = log_interval_probability(
                        (lower-center)/sigma, (upper-center)/sigma
                    )
                else:
                    log_probability = log_normal_cdf(
                        (center-lower)/sigma
                    )
                if not math.isfinite(log_probability):
                    return math.inf
                total -= log_probability
        return total

    bounds = [(0.25, 6.0), (math.log(1e-4), math.log(3.0))] + [
        (-30.0, 30.0) for _ in levels
    ]
    best: tuple[float, list[float]] | None = None
    for start_z, start_sigma in (
        (z_initial, 0.02), (z_initial, 0.1), (1.0, 0.1),
        (2.0, 0.1), (4.0, 0.5),
    ):
        intercepts = []
        for level in levels:
            exact_midpoints = [
                (
                    0.5 * (lower + upper)
                    if math.isfinite(lower)
                    else upper - math.log(2.0)
                ) - start_z * x
                for x, kind, lower, upper in observations[level]
                if kind == "interval" and upper is not None
            ]
            intercepts.append(
                mean(exact_midpoints)
                if exact_midpoints
                else min(lower-start_z*x for x, _, lower, _ in observations[level])
            )
        parameters = [start_z, math.log(start_sigma), *intercepts]
        parameters = [
            min(high, max(low, value))
            for value, (low, high) in zip(parameters, bounds)
        ]
        steps = [0.5, 0.5, *([0.5] * len(levels))]
        score = objective(parameters)
        for _ in range(220):
            improved = False
            for index, (low, high) in enumerate(bounds):
                for direction in (-1.0, 1.0):
                    candidate = list(parameters)
                    candidate[index] = min(
                        high, max(low, candidate[index] + direction * steps[index])
                    )
                    candidate_score = objective(candidate)
                    if candidate_score + 1e-13 < score:
                        parameters, score, improved = candidate, candidate_score, True
            if not improved:
                steps = [step * 0.5 for step in steps]
            if max(steps) < 1e-7:
                break
        if best is None or score < best[0]:
            best = (score, parameters)
    if best is None or not math.isfinite(best[0]):
        raise AnalysisError("shared-z censoring likelihood did not converge")
    parameters = best[1]
    intercepts = dict(zip(levels, parameters[2:]))
    return {
        "predicate_id": "Z_RESOLVED_V2",
        "converged": True,
        "likelihood": "joint-lognormal-interval-right-censored-v1",
        "shared_z": parameters[0],
        "amplitudes": {level: math.exp(value) for level, value in intercepts.items()},
        "common_log_scale": math.exp(parameters[1]),
        "negative_log_likelihood": best[0],
        "interval_bounds_used": True,
        "right_censor_survival_terms_used": True,
        "right_censoring_preserved": True,
    }


def dynamic_equivalence_receipt(
    alpha_samples: Sequence[float],
    eta_samples: Sequence[float],
    z_samples: Sequence[float],
) -> dict[str, Any]:
    if not (len(alpha_samples) == len(eta_samples) == len(z_samples)) or not alpha_samples:
        raise AnalysisError("paired dynamic samples have incompatible lengths")
    deltas = []
    for alpha, eta, z in zip(alpha_samples, eta_samples, z_samples):
        if not all(math.isfinite(value) for value in (alpha, eta, z)) or z <= 0.0:
            raise AnalysisError("paired dynamic replicate is invalid")
        deltas.append(alpha - eta / z)
    lower = quantile(deltas, 0.05)
    upper = quantile(deltas, 0.95)
    return {
        "relation": "alpha - eta/z",
        "replicates": len(deltas),
        "estimate": mean(deltas),
        "ci_level": 0.9,
        "ci": [lower, upper],
        "equivalence_margin": 0.08,
        "maximum_ci_width": 0.1,
        "passed": lower >= -0.08 and upper <= 0.08 and upper-lower <= 0.1,
    }


def helicity_compatibility_receipt(amplitude_samples: Sequence[float]) -> dict[str, Any]:
    samples = _finite(amplitude_samples, "helicity amplitude samples")
    lower = quantile(samples, 0.025)
    upper = quantile(samples, 0.975)
    comparison = 2.0 / math.pi
    return {
        "label": "HELICITY-COMPATIBLE-WITH-2PI",
        "free_amplitude_estimate": mean(samples),
        "ci_level": 0.95,
        "ci": [lower, upper],
        "comparison_value": comparison,
        "comparison_role": "compatibility-only",
        "passed": lower <= comparison <= upper and upper-lower <= 0.12,
    }


def fit_helicity_surface(rows: Sequence[Mapping[str, float]]) -> dict[str, Any]:
    """Fit the preregistered free-amplitude finite-size helicity surface."""
    if len(rows) < 20:
        raise AnalysisError("helicity surface requires at least twenty admitted cells")
    parsed = [
        (float(row["L"]), float(row["beta"]), float(row["g"]))
        for row in rows
    ]
    if not all(L > 1.0 and math.isfinite(beta) and math.isfinite(g) for L,beta,g in parsed):
        raise AnalysisError("helicity surface contains invalid data")
    if len({L for L, _, _ in parsed}) < 4:
        raise AnalysisError("helicity surface requires at least four lattice sizes")
    def solve_three(matrix: list[list[float]], vector: list[float]) -> list[float]:
        augmented = [list(row) + [value] for row, value in zip(matrix, vector)]
        for column in range(3):
            pivot = max(range(column, 3), key=lambda row: abs(augmented[row][column]))
            if abs(augmented[pivot][column]) <= 1e-14:
                raise AnalysisError("helicity profile is rank deficient")
            augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
            scale = augmented[column][column]
            augmented[column] = [value / scale for value in augmented[column]]
            for row in range(3):
                if row == column:
                    continue
                factor = augmented[row][column]
                augmented[row] = [
                    left - factor * right
                    for left, right in zip(augmented[row], augmented[column])
                ]
        return [augmented[index][3] for index in range(3)]

    def profiled(C: float, beta_c: float) -> tuple[float, list[float]]:
        design: list[tuple[float, float, float]] = []
        response: list[float] = []
        for L, beta, g in parsed:
            denominator = 2.0 * (math.log(L) + C)
            if denominator <= 0.0:
                return math.inf, []
            delta = beta - beta_c
            design.append((1.0 + 1.0 / denominator, delta, delta * delta))
            response.append(g)
        gram = [[
            math.fsum(row[i] * row[j] for row in design)
            for j in range(3)
        ] for i in range(3)]
        target = [
            math.fsum(row[i] * value for row, value in zip(design, response))
            for i in range(3)
        ]
        try:
            amplitude, slope, quadratic = solve_three(gram, target)
        except AnalysisError:
            return math.inf, []
        if not (0.35 <= amplitude <= 0.95 and 0.0 <= slope <= 4.0 and -6.0 <= quadratic <= 6.0):
            return math.inf, []
        residuals = [
            value - (amplitude*row[0] + slope*row[1] + quadratic*row[2])
            for row, value in zip(design, response)
        ]
        return math.fsum(value * value for value in residuals), [
            amplitude, C, slope, quadratic, beta_c,
        ]

    amplitude_starts = (0.45, 0.65, 0.85)
    best: tuple[float, list[float]] | None = None
    for c_index in range(122):
        C = -0.5 + 0.5 * c_index
        for beta_index in range(81):
            beta_c = 1.04 + 0.002 * beta_index
            score, parameters = profiled(C, beta_c)
            if parameters and (best is None or score < best[0]):
                best = (score, parameters)
    if best is not None:
        C = best[1][1]
        beta_c = best[1][4]
        steps = [0.25, 0.001]
        for _ in range(120):
            improved = False
            for index, direction in ((0, -1.0), (0, 1.0), (1, -1.0), (1, 1.0)):
                candidate_C = min(60.0, max(-0.5, C + (direction*steps[0] if index == 0 else 0.0)))
                candidate_beta = min(1.2, max(1.04, beta_c + (direction*steps[1] if index == 1 else 0.0)))
                score, parameters = profiled(candidate_C, candidate_beta)
                if parameters and score + 1e-15 < best[0]:
                    best = (score, parameters)
                    C, beta_c, improved = candidate_C, candidate_beta, True
            if not improved:
                steps = [step * 0.5 for step in steps]
            if max(steps) < 1e-9:
                break
    # Execute the three preregistered Acrit starts explicitly.  The profiled
    # surface above supplies a deterministic global-grid guard; these full
    # five-parameter coordinate searches make the recorded amplitude starts
    # operational facts rather than decorative metadata.
    full_bounds = (
        (0.35, 0.95), (-0.5, 60.0), (0.0, 4.0), (-6.0, 6.0), (1.04, 1.2)
    )

    def full_objective(parameters: Sequence[float]) -> float:
        amplitude, C, slope, quadratic, beta_c = parameters
        residuals: list[float] = []
        for L, beta, value in parsed:
            denominator = 2.0 * (math.log(L) + C)
            if denominator <= 0.0:
                return math.inf
            delta = beta - beta_c
            fitted = (
                amplitude * (1.0 + 1.0 / denominator)
                + slope * delta + quadratic * delta * delta
            )
            residuals.append(value - fitted)
        score = math.fsum(value * value for value in residuals)
        return score if math.isfinite(score) else math.inf

    for amplitude_start in amplitude_starts:
        parameters = [amplitude_start, 5.0, 1.0, 0.0, 1.12]
        score = full_objective(parameters)
        steps = [
            (high - low) / 8.0 for low, high in full_bounds
        ]
        for _ in range(220):
            improved = False
            for index, (low, high) in enumerate(full_bounds):
                for direction in (-1.0, 1.0):
                    candidate = list(parameters)
                    candidate[index] = min(
                        high,
                        max(low, candidate[index] + direction * steps[index]),
                    )
                    candidate_score = full_objective(candidate)
                    if candidate_score + 1e-15 < score:
                        parameters, score, improved = candidate, candidate_score, True
            if not improved:
                steps = [step * 0.5 for step in steps]
            if max(steps) < 1e-9:
                break
        if best is None or score < best[0]:
            best = (score, parameters)
    if best is None or not math.isfinite(best[0]):
        raise AnalysisError("free-amplitude helicity surface did not converge")
    names = ("Acrit","C","S","Q","beta_c")
    return {
        "converged": True,
        "surface": "Acrit*(1+1/(2*(log(L)+C)))+S*(beta-beta_c)+Q*(beta-beta_c)^2",
        "parameters": dict(zip(names,best[1])),
        "optimizer_initial_amplitudes": list(amplitude_starts),
        "optimizer_initial_amplitudes_executed": True,
        "profiled_linear_grid_guard_executed": True,
        "sum_squared_error": best[0],
        "rows": len(parsed),
    }


INVALID_PRIORITY = (
    "INVALID-SCHEMA",
    "INVALID-PROVENANCE",
    "INVALID-SEED",
    "INVALID-CALIBRATION",
    "INVALID-SAME-CHAIN",
    "INVALID-STATIONARITY",
    "INVALID-CENSOR-CAP",
)


def adjudicate(
    *,
    invalid_reasons: Sequence[str],
    spatial_by_beta: Mapping[str, bool],
    temporal_by_beta: Mapping[str, bool],
    has_spatial_power_global: bool,
    has_temporal_power_global: bool,
    z_resolved_by_beta: Mapping[str, bool],
    dynamic_by_beta: Mapping[str, bool],
    helicity_locations: Sequence[float],
    critical_censor_count: int,
) -> dict[str, Any]:
    """Apply the preregistered mutually-exclusive deterministic partition."""
    beta_keys = ("1.10", "1.12", "1.14", "1.18")
    maps = (spatial_by_beta, temporal_by_beta, z_resolved_by_beta, dynamic_by_beta)
    if any(tuple(sorted(mapping)) != tuple(sorted(beta_keys)) for mapping in maps):
        raise AnalysisError("by-beta maps do not have the frozen critical domain")
    if any(reason not in INVALID_PRIORITY for reason in invalid_reasons):
        raise AnalysisError("adjudication received an unknown invalid reason")
    if type(has_spatial_power_global) is not bool or type(has_temporal_power_global) is not bool:
        raise AnalysisError("global channel flags must be explicit booleans")
    present = [reason for reason in INVALID_PRIORITY if reason in invalid_reasons]
    if present:
        scientific_truth = {
            "JOINT-COMPATIBLE": False,
            "Z-CENSORED": False,
            "SPATIAL-ONLY": False,
            "TEMPORAL-ONLY": False,
            "HELICITY-ONLY": False,
            "NULL": False,
            "PARTIAL": False,
        }
        return {
            "invalid_reasons_present": present,
            "critical_censor_count": critical_censor_count,
            "critical_censor_fraction": critical_censor_count / 20.0,
            "spatial_power_by_beta": dict(spatial_by_beta),
            "temporal_power_by_beta": dict(temporal_by_beta),
            "Z_RESOLVED_V2_by_beta": dict(z_resolved_by_beta),
            "dynamic_equivalence_by_beta": dict(dynamic_by_beta),
            "helicity_compatibility_locations": list(helicity_locations),
            "joint_passing_betas": [],
            "unresolved_colocation_betas": [],
            "has_spatial_power": has_spatial_power_global,
            "has_temporal_power": has_temporal_power_global,
            "has_helicity_compatibility": bool(helicity_locations),
            "joint_witness_beta_or_null": None,
            "z_censored_witness_beta_or_null": None,
            "scientific_predicate_truth": scientific_truth,
            "terminal_token": present[0],
        }
    joint: list[float] = []
    unresolved: list[float] = []
    for key in beta_keys:
        beta = float(key)
        colocated = bool(spatial_by_beta[key] and temporal_by_beta[key])
        helicity_near = any(abs(beta-location) <= 0.04 + 1e-12 for location in helicity_locations)
        if colocated and z_resolved_by_beta[key] and dynamic_by_beta[key] and helicity_near:
            joint.append(beta)
        elif colocated and not z_resolved_by_beta[key]:
            unresolved.append(beta)
    spatial = has_spatial_power_global
    temporal = has_temporal_power_global
    helicity = bool(helicity_locations)
    no_sets = not joint and not unresolved
    truth = {
        "JOINT-COMPATIBLE": bool(joint),
        "Z-CENSORED": not joint and bool(unresolved),
        "SPATIAL-ONLY": no_sets and spatial and not temporal and not helicity,
        "TEMPORAL-ONLY": no_sets and temporal and not spatial and not helicity,
        "HELICITY-ONLY": no_sets and helicity and not spatial and not temporal,
        "NULL": no_sets and not spatial and not temporal and not helicity,
        "PARTIAL": no_sets and sum((spatial, temporal, helicity)) >= 2,
    }
    if sum(truth.values()) != 1:
        raise AnalysisError("scientific terminal partition is not exact")
    token = next(name for name, value in truth.items() if value)
    return {
        "invalid_reasons_present": [],
        "critical_censor_count": critical_censor_count,
        "critical_censor_fraction": critical_censor_count / 20.0,
        "spatial_power_by_beta": dict(spatial_by_beta),
        "temporal_power_by_beta": dict(temporal_by_beta),
        "Z_RESOLVED_V2_by_beta": dict(z_resolved_by_beta),
        "dynamic_equivalence_by_beta": dict(dynamic_by_beta),
        "helicity_compatibility_locations": list(helicity_locations),
        "joint_passing_betas": joint,
        "unresolved_colocation_betas": unresolved,
        "has_spatial_power": spatial,
        "has_temporal_power": temporal,
        "has_helicity_compatibility": helicity,
        "joint_witness_beta_or_null": min(joint) if joint else None,
        "z_censored_witness_beta_or_null": min(unresolved) if unresolved and not joint else None,
        "scientific_predicate_truth": truth,
        "terminal_token": token,
    }
