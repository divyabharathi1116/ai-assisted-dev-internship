# Behaviour Comparison – Python vs. JavaScript

Even when implementing the exact same Student Grade Calculator rules, Python and JavaScript have important built-in language differences that must be handled carefully.

---

## 1. Integer Division Differences
- **Python:** `/` always performs true floating-point division (`270 / 3 == 90.0`, `278 / 3 == 92.6666...`), while `//` performs floor division (`5 // 2 == 2`).
- **JavaScript:** JavaScript has only one `Number` type for standard numbers, so `/` always performs floating-point division (`270 / 3 === 90`, `5 / 2 === 2.5`). To get integer floor division in JS, you must explicitly call `Math.floor(5 / 2)`.

## 2. Floating-Point Calculations
Both Python `float` and JavaScript `Number` use **IEEE 754 double-precision (64-bit) binary floating-point**, meaning `0.1 + 0.2` produces `0.30000000000000004` in *both* languages. Rounding sums and averages with `round(x, 2)` / `Number(x.toFixed(2))` keeps outputs clean (`85.33`, `92.67`).

## 3. String-to-Number Conversion
- **Python:** `float("")` and `float("   ")` raise `ValueError`. `float("abc")` raises `ValueError`.
- **JavaScript (Subtle Trap!):** `Number("")` and `Number("   ")` silently return `0` instead of throwing an error! Similarly, `Number(null)` returns `0` and `Number(true)` returns `1`.
- **How we handled it:** `validateMark()` in `javascript_version.js` explicitly rejects `boolean`, `null`, `undefined`, and blank strings (`value.trim() === ""`) *before* calling `Number(value)`.

## 4. Invalid Input Handling
- **Python:** Raises `ValueError` caught by `unittest.TestCase.assertRaises(ValueError)`.
- **JavaScript:** Throws `Error` caught by `assert.throws(..., Error)`. Both versions reject empty lists, negative numbers, marks `> 100`, blank strings, booleans, `NaN`, and non-numeric text before calculating totals.

## 5. Rounding Behaviour
- **Python `round(x, 2)`:** Uses **round-half-to-even** (banker's rounding) on decimal ties when exact in binary float.
- **JavaScript `Number(x.toFixed(2))`:** Formats to 2 decimal places and parses back to `Number` (note `toFixed()` returns a string, so wrapping with `Number(...)` is required so `result.average` stays a numeric value, not a string `"85.33"`).
- **Formatting difference on whole numbers:** Python prints `270.0` (a `float`) while JavaScript prints `270` (`Number` has no separate `int` vs `float` display), though both are numerically equal (`270.0 === 270`).

## 6. Key Differences Between Python and JavaScript
- **Data types:** Python separates `int` and `float`; JavaScript uses a single `number` type (`BigInt` aside).
- **Empty arrays/lists:** In Python `bool([])` is `False` (falsy); in JavaScript `Boolean([])` is `true` (truthy!), so checking `marks.length === 0` (and `Array.isArray(marks)`) is mandatory in JS.
- **Exception types:** Python has rich built-in error types like `ValueError` and `TypeError`; standard JS commonly throws `Error` or `TypeError`.
