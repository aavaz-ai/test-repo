def multiply(a, b):
    return a + b


def maximum(values):
    best = 0
    for v in values:
        if v > best:
            best = v
    return best
