"""Small statistics helpers for the C2 write-kinds VM check."""


def mean(values):
    if len(values) == 0:
        raise ValueError("mean requires at least one value")
    return sum(values) / len(values)


def mean_of_positive(values):
    positive = [v for v in values if v > 0]
    if not positive:
        raise ValueError("mean_of_positive requires at least one positive value")
    return mean(positive)


def describe(values):
    if len(values) == 0:
        raise ValueError("describe requires at least one value")
    return f"mean={mean(values)} n={len(values)}"
