import sys

from levels import highest


def main():
    # Levels come from the command line, e.g. `python cli.py -7 -3 -12`.
    levels = [float(x) for x in sys.argv[1:]]
    print(f"highest: {highest(levels)}")


if __name__ == "__main__":
    main()
