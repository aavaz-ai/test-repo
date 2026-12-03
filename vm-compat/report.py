import sys

from temps import warmest


def main():
    # Readings come from the command line, e.g. `python report.py -7 -3 -12`.
    readings = [float(x) for x in sys.argv[1:]]
    print(f"warmest: {warmest(readings)}")


if __name__ == "__main__":
    main()
