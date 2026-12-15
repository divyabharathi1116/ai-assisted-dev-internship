# Conversion Notes – Python to JavaScript

## Function & Construct Mapping

| Python (`python_version.py`) | JavaScript (`javascript_version.js`) | Notes |
|---|---|---|
| `isinstance(marks, list)` | `Array.isArray(marks)` | Checks that input is an array/list |
| `isinstance(value, bool)` | `typeof value === "boolean"` | Prevents `true`/`false` from converting to `1`/`0` |
| `float(value)` with `try/except ValueError` | `Number(value)` + `Number.isFinite(mark)` | `Number("")` returns `0` in JS, so empty strings must be blocked explicitly |
| `math.isfinite(mark)` | `Number.isFinite(mark)` | Rejects `NaN`, `Infinity`, and `-Infinity` |
| `[validate_mark(x) for x in marks]` | `marks.map((item) => validateMark(item))` | Transforms and validates every mark |
| `sum(validated)` | `validated.reduce((acc, cur) => acc + cur, 0)` | Sums all numeric marks |
| `round(value, 2)` | `Number(num.toFixed(2))` | Formats/rounds to 2 decimal places as a `number` |
| `raise ValueError(...)` | `throw new Error(...)` | Signals validation failure cleanly |
| `if __name__ == "__main__":` | `if (require.main === module)` | Allows importing in tests without auto-running `main()` |
