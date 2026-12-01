"""Profile the calculator with cProfile and save results to profile.prof.

Run:  uv run python scripts/profile_entry.py
View: uv run python -m pstats profile.prof
"""

import cProfile
import pstats

from ci_demo import add, divide, multiply, subtract


def workload() -> float:
    total = 0.0
    for i in range(1, 200_000):
        total = add(total, multiply(i, 2))
        total = subtract(total, divide(i, 2))
    return total


def main() -> None:
    profiler = cProfile.Profile()
    profiler.enable()
    workload()
    profiler.disable()
    profiler.dump_stats("profile.prof")
    pstats.Stats(profiler).sort_stats("cumulative").print_stats(8)


if __name__ == "__main__":
    main()
