# Profiling Results – Using cProfile

## 1. What Profiling Means
**Profiling** measures how much time each function spends during program execution and how many times functions or methods are called. Instead of guessing which line is slow, a profiler gives concrete timing evidence.

## 2. How `cProfile` Was Used
`profiler.py` wraps both `find_duplicates_slow(sample_data)` and `find_duplicates_fast(sample_data)` (`n = 4000`, with `400` duplicates) using `cProfile.Profile()` and formats the output with `pstats.Stats(...).sort_stats("cumtime")`.

Command executed:
```powershell
py profiler.py
```

## 3. Observed `cProfile` Output

### Slow Nested Loops (`find_duplicates_slow`)
```text
         403 function calls in 0.843 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.842    0.842    0.842    0.842 slow_version.py:4(find_duplicates_slow)
      400    0.000    0.000    0.000    0.000 {method 'append' of 'list' objects}
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
        1    0.000    0.000    0.000    0.000 {built-in method builtins.len}
```

### Optimized Dictionary (`find_duplicates_fast`)
```text
         4003 function calls in 0.002 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.002    0.002    0.002    0.002 optimized_version.py:4(find_duplicates_fast)
     4000    0.001    0.000    0.001    0.000 {method 'get' of 'dict' objects}
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}
        1    0.000    0.000    0.000    0.000 {method 'items' of 'dict' objects}
```

## 4. Which Operation Caused the Slowdown
Almost all **0.842 seconds** (`99.9%` of total time) were spent directly inside `find_duplicates_slow` executing nested `for i` / `for j` comparisons (~8 million pairs for `n = 4000`) plus linear `values[i] not in duplicates` list scans.

## 5. Original Execution Time
- **`cProfile` execution time (`n = 4000`):** `0.843 seconds` (vs. `0.002 seconds` for the optimized version).
- **Benchmark wall-clock / `timeit` mean (`n = 4000`):** `442.444 ms` (vs. `0.639 ms` optimized).
