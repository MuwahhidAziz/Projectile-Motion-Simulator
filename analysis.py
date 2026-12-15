import builtins
from math import sqrt


def mean(values):
    values = tuple(values)
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


def variance(values, center=None):
    values = tuple(values)
    if len(values) < 2:
        raise ValueError("at least two values are required")
    center = mean(values) if center is None else center
    return sum((value - center) ** 2 for value in values) / (len(values) - 1)


def stddev(values, center=None):
    return sqrt(variance(values, center))


def stderror(values, center=None):
    values = tuple(values)
    return stddev(values, center) / sqrt(len(values))


def error(exp, theo):
    if theo == 0:
        raise ValueError("theoretical value must not be zero")
    return (exp - theo) / theo * 100


def mean_absolute_error(actual, expected):
    actual, expected = _paired(actual, expected)
    return mean(abs(a - e) for a, e in zip(actual, expected))


def root_mean_square_error(actual, expected):
    actual, expected = _paired(actual, expected)
    return sqrt(mean((a - e) ** 2 for a, e in zip(actual, expected)))


def maximum_absolute_error(actual, expected):
    actual, expected = _paired(actual, expected)
    return max(abs(a - e) for a, e in zip(actual, expected))


def bias(actual, expected):
    actual, expected = _paired(actual, expected)
    return mean(a - e for a, e in zip(actual, expected))


def _paired(actual, expected):
    actual, expected = tuple(actual), tuple(expected)
    if not actual or len(actual) != len(expected):
        raise ValueError("actual and expected must be non-empty sequences of equal length")
    return actual, expected


def motion_error(engine, samples=201):
    """Compare ideal and drag-aware motion at the same times up to shared impact."""
    if samples < 2:
        raise ValueError("samples must be at least 2")

    ideal_time = engine.time
    real_time = engine.time_real
    common_time = min(ideal_time, real_time)
    times = tuple(common_time * i / (samples - 1) for i in builtins.range(samples))

    series = {
        "x": ([engine.x(t) for t in times], [engine.x_real(t) for t in times]),
        "y": ([engine.y(t) for t in times], [engine.y_real(t) for t in times]),
        "vx": ([engine.vx(t) for t in times], [engine.vx_real(t) for t in times]),
        "vy": ([engine.vy(t) for t in times], [engine.vy_real(t) for t in times]),
    }

    trajectory = {
        name: {
            "mae": mean_absolute_error(real, ideal),
            "rmse": root_mean_square_error(real, ideal),
            "max_absolute_error": maximum_absolute_error(real, ideal),
            "bias": bias(real, ideal),
        }
        for name, (ideal, real) in series.items()
    }

    ideal_events = {
        "flight_time": ideal_time,
        "maximum_height": engine.height,
        "range": engine.x(ideal_time),
    }
    real_events = {
        "flight_time": real_time,
        "maximum_height": engine.height_real,
        "range": engine.range_real,
    }
    events = {}
    for name, ideal in ideal_events.items():
        real = real_events[name]
        absolute_error = abs(real - ideal)
        events[name] = {
            "ideal": ideal,
            "real": real,
            "absolute_error": absolute_error,
            "percent_error": absolute_error / abs(ideal) * 100 if ideal else None,
        }

    return {
        "common_time": common_time,
        "trajectory": trajectory,
        "events": events,
    }


def rmse(values, theo=None):
    values = tuple(values)
    expected = (mean(values),) * len(values) if theo is None else (
        (theo,) * len(values) if isinstance(theo, (int, float)) else tuple(theo)
    )
    return root_mean_square_error(values, expected)


def range(values):
    values = tuple(values)
    if not values:
        raise ValueError("values must not be empty")
    return max(values) - min(values)


__all__ = [
    "mean",
    "variance",
    "stddev",
    "stderror",
    "error",
    "rmse",
    "range",
    "mean_absolute_error",
    "root_mean_square_error",
    "maximum_absolute_error",
    "bias",
    "motion_error",
]
