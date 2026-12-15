"""Profile slow_version.py and optimized_version.py using cProfile."""

import cProfile
import io
import pstats

from benchmark import build_sample_data
from optimized_version import find_duplicates_fast
from slow_version import find_duplicates_slow


def profile_function(func, data, label):
    """Run cProfile on func(data) and print top functions sorted by cumulative time."""
    print(f"\n=== cProfile Results: {label} (n={len(data)}) ===")
    profiler = cProfile.Profile()
    profiler.enable()
    func(data)
    profiler.disable()

    stream = io.StringIO()
    stats = pstats.Stats(profiler, stream=stream).sort_stats("cumtime")
    stats.print_stats(10)
    print(stream.getvalue())


if __name__ == "__main__":
    sample_data = build_sample_data(4000)
    profile_function(find_duplicates_slow, sample_data, "Slow Nested Loops")
    profile_function(find_duplicates_fast, sample_data, "Optimized Dictionary")
