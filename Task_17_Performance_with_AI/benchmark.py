"""Benchmark slow_version.py vs. optimized_version.py using time, timeit, and statistics."""

import statistics
import time
import timeit

from optimized_version import find_duplicates_fast
from slow_version import find_duplicates_slow


def build_sample_data(size=4000):
    """Build a deterministic sample list containing both unique and duplicate values."""
    base = list(range(size - 400))
    duplicates = list(range(0, 400))
    return base + duplicates


def measure_with_timeit(func, data, repeats=5, number=1):
    """Return list of elapsed times in milliseconds across multiple runs."""
    raw_seconds = timeit.repeat(lambda: func(data), repeat=repeats, number=number)
    return [(t / number) * 1000.0 for t in raw_seconds]


def run_benchmark():
    """Run correctness check, small-input benchmark, and large-input benchmark."""
    small_data = [10, 20, 10, 30, 40, 20]
    large_data = build_sample_data(4000)

    # Verify identical outputs before timing
    assert find_duplicates_slow(small_data) == find_duplicates_fast(small_data)
    assert find_duplicates_slow(large_data) == find_duplicates_fast(large_data)

    # Single wall-clock comparison on large_data using time.perf_counter()
    t0 = time.perf_counter()
    slow_res = find_duplicates_slow(large_data)
    slow_wall_ms = (time.perf_counter() - t0) * 1000.0

    t1 = time.perf_counter()
    fast_res = find_duplicates_fast(large_data)
    fast_wall_ms = (time.perf_counter() - t1) * 1000.0

    assert slow_res == fast_res

    # Multi-iteration timeit measurements using statistics
    small_slow_ms = measure_with_timeit(find_duplicates_slow, small_data, repeats=5, number=1000)
    small_fast_ms = measure_with_timeit(find_duplicates_fast, small_data, repeats=5, number=1000)

    large_slow_ms = measure_with_timeit(find_duplicates_slow, large_data, repeats=5, number=1)
    large_fast_ms = measure_with_timeit(find_duplicates_fast, large_data, repeats=5, number=1)

    large_slow_mean = statistics.mean(large_slow_ms)
    large_fast_mean = statistics.mean(large_fast_ms)
    improvement_pct = ((large_slow_mean - large_fast_mean) / large_slow_mean) * 100.0
    speedup = large_slow_mean / large_fast_mean

    print("=== Output Equivalence Check ===")
    print(f"Large list size: {len(large_data)}, duplicate count: {len(fast_res)}")
    print("Outputs identical: True")

    print("\n=== Small List Benchmark (6 items, 1000 calls/repeat) ===")
    print(f"Slow mean: {statistics.mean(small_slow_ms):.6f} ms/call")
    print(f"Fast mean: {statistics.mean(small_fast_ms):.6f} ms/call")

    print("\n=== Large List Benchmark (4000 items, 5 repeats) ===")
    print(f"Slow single wall-clock (time): {slow_wall_ms:.3f} ms")
    print(f"Fast single wall-clock (time): {fast_wall_ms:.3f} ms")
    print(f"Slow mean (timeit): {large_slow_mean:.3f} ms (median: {statistics.median(large_slow_ms):.3f} ms)")
    print(f"Fast mean (timeit): {large_fast_mean:.3f} ms (median: {statistics.median(large_fast_ms):.3f} ms)")
    print(f"Improvement: {improvement_pct:.2f}% faster ({speedup:.1f}x speedup)")


if __name__ == "__main__":
    run_benchmark()
