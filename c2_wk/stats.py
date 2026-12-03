"""Small statistics helpers for the C2 write-kinds VM check."""


def mean(values):
    if len(values) == 0:
        raise ValueError("mean requires at least one value")
    total = 0
    for v in values:
        total = total + v
    return total / len(values)


def mean_of_positive(values):
    positive = []
    for v in values:
        if v > 0:
            positive.append(v)
    if len(positive) == 0:
        raise ValueError("mean_of_positive requires at least one positive value")
    total = 0
    for v in positive:
        total = total + v
    return total / len(positive)


def describe(values):
    if len(values) == 0:
        raise ValueError("describe requires at least one value")
    return "mean=" + str(mean(values)) + " n=" + str(len(values))
