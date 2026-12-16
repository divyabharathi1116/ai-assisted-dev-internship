# What I Learned – Project Rules (`AGENTS.md`)

1. **`AGENTS.md` prevents structural drift:** Without project rules, AI tends to drop new logic directly into `main()` and skip unit tests. With `AGENTS.md`, it placed business logic in `task_manager.py` and added matching tests in `test_task_manager.py`.
2. **Explicit negative rules protect the workspace:** Writing *"Never introduce unnecessary dependencies"* and *"Never modify unrelated files"* keeps the agent focused and predictable.
3. **PowerShell command definitions save debugging time:** Specifying `py main.py` and `py -m unittest test_task_manager.py -v` in `AGENTS.md` ensures the agent verifies code with commands that actually work on Windows.
