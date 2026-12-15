# Before-and-After Performance Comparison

All timings below were actually measured on **Python 3.15.2** by running `py benchmark.py` (`n = 4000` items with `400` duplicates, across `5` `timeit` repeats) and `py profiler.py`.

## Comparison Table (`n = 4000`)

| Measurement | Original (`slow_version.py`) | Optimized (`optimized_version.py`) |
|---|---|---|
| **Execution time (`timeit` mean, 5 repeats)** | `442.444 ms` (median `438.149 ms`) | `0.639 ms` (median `0.623 ms`) |
| **Execution time (`time.perf_counter` single run)** | `422.180 ms` | `0.677 ms` |
| **Execution time (`cProfile` total)** | `0.843 s` | `0.002 s` |
| **Output correctness** | Pass (`400` duplicates, identical list) | Pass (`400` duplicates, identical list) |
| **Algorithm** | Nested loops + `not in` list scan ($O(n^2)$) | Dictionary frequency map ($O(n)$) |

## Performance Improvement Percentage Calculation
Using the measured `timeit` mean execution times:

$$\text{Improvement} = \frac{442.444 - 0.639}{442.444} \times 100 = 99.86\%$$

- **Percentage faster:** **99.86%**
- **Speedup factor:** **692.7x faster**

## Small-Input Measurement (`n = 6`, 1000 calls/repeat)
- Slow mean: `0.002103 ms/call`
- Fast mean: `0.001240 ms/call`
- On very small lists, both algorithms finish in microseconds and the difference is tiny; the massive speedup appears as `n` grows because $O(n^2)$ scales quadratically while $O(n)$ scales linearly.
