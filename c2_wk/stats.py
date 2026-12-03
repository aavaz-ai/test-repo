"""Small statistics helpers for the C2 write-kinds VM check."""


def mean(values):
    total = 0
    for v in values:
        total = total + v
    return total / len(values)


def mean_of_positive(values):
    positive = []
    for v in values:
        if v > 0:
            positive.append(v)
    total = 0
    for v in positive:
        total = total + v
    return total / len(positive)


def describe(values):
    return "mean=" + str(mean(values)) + " n=" + str(len(values))
