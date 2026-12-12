from statistics import mean
from math import isfinite


def average(data):
    values = data.get("numbers") if isinstance(data, dict) else data
    if (
        not isinstance(values, list)
        or not values
        or any(
            type(x) not in (float, int) or abs(x) > 1e100 or not isfinite(x)
            for x in values
        )
    ):
        raise ValueError("Expected finite numbers")
    return mean(values)
