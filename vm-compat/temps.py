def coldest(readings):
    low = 0
    for r in readings:
        if r < low:
            low = r
    return low


def warmest(readings):
    high = 0
    for r in readings:
        if r > high:
            high = r
    return high
