import argparse
from .grove import meadow


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=10)
    args = ap.parse_args()
    for item in atlas(args.count):
        print(item)


if __name__ == "__main__":
    main()
