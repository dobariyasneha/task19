"""Command line entry point: python -m ci_demo.cli 6 / 3"""

import sys

from colorama import Fore, init

from ci_demo.calculator import add, divide, multiply, subtract

OPS = {"+": add, "-": subtract, "*": multiply, "/": divide}


def run(argv: list[str]) -> int:
    init(autoreset=True)
    if len(argv) != 3 or argv[1] not in OPS:
        print(Fore.RED + "usage: cli <a> <+|-|*|/> <b>")
        return 2
    try:
        result = OPS[argv[1]](float(argv[0]), float(argv[2]))
    except (ValueError, ZeroDivisionError) as exc:
        print(Fore.RED + f"error: {exc}")
        return 1
    print(Fore.GREEN + f"result: {result}")
    return 0


def main() -> None:
    sys.exit(run(sys.argv[1:]))


if __name__ == "__main__":
    main()
