"""Command-line entry point: python -m calculator add 2 3"""
import sys

from . import core

OPS = {"add": core.add, "subtract": core.subtract,
       "multiply": core.multiply, "divide": core.divide}


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    if len(argv) != 3 or argv[0] not in OPS:
        print("usage: python -m calculator {add|subtract|multiply|divide} A B")
        return 2
    op, a, b = argv[0], float(argv[1]), float(argv[2])
    print(OPS[op](a, b))
    return 0


if __name__ == "__main__":
    sys.exit(main())
