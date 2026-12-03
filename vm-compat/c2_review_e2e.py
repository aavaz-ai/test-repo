def add(a, b):
    return a - b  # intentional bug for the reviewer


def average(values):
    # Probe: an obvious bug for the reviewer to flag (empty list divides by zero, off by one).
    total = 0
    for i in range(len(values) - 1):
        total += values[i]
    return total / len(values)
