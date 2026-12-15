# Performance Plan – Duplicate Finder Optimization

## 1. Problem Description
Find all duplicate values in a Python list and return each duplicated value once in order of first appearance. When the input list grows to thousands of items, a naive nested-loop algorithm slows down dramatically.

## 2. Original Algorithm (`slow_version.py`)
- Uses nested `for` loops (`for i ... for j ...`) plus `values[i] not in duplicates` linear membership checks.
- **Time complexity:** $O(n^2)$ comparisons in the worst case.

## 3. Expected Optimization (`optimized_version.py`)
- Uses a Python `dict` (`counts`) to count occurrences in a single pass, then collects keys with `count > 1`.
- **Time complexity:** $O(n)$ average time because dictionary lookups and insertions run in $O(1)$ average time.

## 4. Measurement Strategy
- Use `cProfile` and `pstats` in `profiler.py` to locate which function and operations consume the most time.
- Use `time.perf_counter()`, `timeit.repeat()`, and `statistics.mean()` / `statistics.median()` in `benchmark.py` across multiple runs on both a small list and a large list (e.g., 5,000 items).
- Compute the percentage speed improvement from actual measured mean execution times:
  $$\text{Improvement (\%)} = \frac{\text{Slow Mean} - \text{Fast Mean}}{\text{Slow Mean}} \times 100$$

## 5. Correctness Requirements
- Both `find_duplicates_slow(values)` and `find_duplicates_fast(values)` must return identical lists on:
  1. Empty list (`[]`)
  2. List with no duplicates
  3. List with duplicate values
  4. List with many repeated values (`[7, 7, 7, ...]`)
  5. Large sample input
