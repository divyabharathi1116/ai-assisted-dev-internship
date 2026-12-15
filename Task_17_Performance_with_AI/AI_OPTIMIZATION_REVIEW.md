# AI Optimization Review

## 1. AI Optimization Suggestions
After profiling `find_duplicates_slow()`, AI suggested two faster $O(n)$ approaches:
1. Using a Python `set` (`seen`) plus a `duplicates` set.
2. Using a Python `dict` (`counts`) to count occurrences in one pass and filter `[item for item, count in counts.items() if count > 1]`.

## 2. Which Suggestion Was Implemented & Why
The **dictionary frequency map (`counts`)** was chosen in `optimized_version.py` because Python `dict` preserves insertion order. Unlike an unordered `set`, `[item for item, count in counts.items() if count > 1]` guarantees the **exact same list order** as `find_duplicates_slow()` for every input.

## 3. Why the Optimized Algorithm Is Faster
- `slow_version.py` performs up to $n(n - 1) / 2$ comparisons plus repeated linear `not in duplicates` scans ($O(n^2)$).
- `optimized_version.py` performs one pass of $n$ dictionary lookups/updates ($O(1)$ average each) and one short comprehension over unique items ($O(n)$ total), reducing `timeit` mean time for `4000` items from `442.444 ms` to `0.639 ms` (**99.86% improvement**).

## 4. Did the Output Remain Identical?
**Yes.** Both `benchmark.py` (`assert slow_res == fast_res`) and all 5 test methods in `test_performance.py` confirmed identical list output and order across empty lists, unique lists, duplicate lists, repeated values, and large inputs.

## 5. What I Would Improve Next Time
- Benchmark across multiple input sizes (`n = 100, 1000, 4000, 10000`) to plot how $O(n^2)$ diverges from $O(n)$.
- Also compare `collections.Counter` against manual `dict.get()` counting.
