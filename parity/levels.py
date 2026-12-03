def lowest(levels):
    low = 0
    for v in levels:
        if v < low:
            low = v
    return low


def highest(levels):
    high = 0
    for v in levels:
        if v > high:
            high = v
    return high
