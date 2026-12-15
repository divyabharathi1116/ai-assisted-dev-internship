Done: Profiled a slow Python function, implemented an AI-assisted optimization, measured performance and verified output correctness.

# Python Performance Optimization and Benchmarking

## Overview
This project demonstrates a disciplined performance-engineering workflow in Python: write a deliberately slow $O(n^2)$ nested-loop duplicate finder (`slow_version.py`), profile it with `cProfile` (`profiler.py`), implement an $O(n)$ dictionary-based optimization (`optimized_version.py`), verify identical outputs (`test_performance.py`), and benchmark before/after timings with `time`, `timeit`, and `statistics` (`benchmark.py`).

## Project Files
- `slow_version.py` — Original $O(n^2)$ nested-loop implementation.
- `optimized_version.py` — Optimized $O(n)$ dictionary implementation preserving first-appearance order.
- `benchmark.py` — Multi-run timing comparison (`time`, `timeit`, `statistics`).
- `profiler.py` — `cProfile` + `pstats` hotspot analysis.
- `test_performance.py` — `unittest` suite checking output equivalence across 5 test scenarios.
- `PERFORMANCE_PLAN.md` — Problem statement, complexity expectations, and measurement strategy.
- `PROFILING_RESULTS.md` — Observed `cProfile` hotspots and explanation.
- `BEFORE_AFTER_COMPARISON.md` — Measured timings and `99.86%` improvement calculation.
- `AI_OPTIMIZATION_REVIEW.md` — AI suggestions evaluated and trade-offs explained.
- `TEST_RESULTS.md` — Summary of all 5 correctness test cases.

## Setup Instructions
- **Python 3** (verified on **Python 3.15.2**; standard library only: `time`, `timeit`, `cProfile`, `pstats`, `statistics`, `unittest`).

```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_17_Performance_with_AI
```

## Execution & Benchmark Commands
Run the individual scripts:
```powershell
py slow_version.py
py optimized_version.py
```

Run unit tests (output correctness):
```powershell
py test_performance.py
```

Run `cProfile` profiling:
```powershell
py profiler.py
```

Run the multi-iteration benchmark:
```powershell
py benchmark.py
```

## Measured Summary (`n = 4000`)
- **Slow mean (`timeit`):** `442.444 ms`
- **Optimized mean (`timeit`):** `0.639 ms`
- **Speedup:** **99.86% faster (692.7x speedup)** with **100% identical outputs**.

## What I Learned
- **Always profile before optimizing:** `cProfile` proved `99.9%` of runtime was inside `find_duplicates_slow`'s nested loop.
- **Data structures drive performance:** Switching from $O(n^2)$ nested loops to an $O(n)$ Python `dict` delivered a `692.7x` speedup at `n = 4000` while preserving exact output order.
- **Verify correctness alongside speed:** Running `test_performance.py` ensures optimizations never silently change edge-case outputs.
