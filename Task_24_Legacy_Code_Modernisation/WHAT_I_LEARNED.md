# What I Learned – Safe Legacy Code Modernisation

1. **Tests first protect legacy behaviour:** Running `test_legacy.py` before writing `refactored/marks_calculator.py` caught every grade boundary (`49.99` vs `50.0`) and invalid-input edge case upfront.
2. **Keep the original untouched during migration:** Running `test_regression.py` directly against both modules guarantees exact parity without relying on memory.
3. **Upgrade incrementally:** Adding type hints (`TypedDict`, union types) and `math.isfinite()` *after* modularizing kept each step easy to verify.
