# What I Learned – Public API Integration

1. **Separate permanent vs. transient failures:** Retrying timeouts or `503` errors improves reliability, while retrying empty or unknown city names wastes time and API quota.
2. **Validate third-party JSON payloads:** Never assume external API fields (`results`, `current`, `temperature_2m`) are always present; check them explicitly before indexing.
3. **Mock network calls in unit tests:** Injecting a mock `session` and `sleep_fn` makes retry and backoff tests fast, deterministic, and offline-safe.
