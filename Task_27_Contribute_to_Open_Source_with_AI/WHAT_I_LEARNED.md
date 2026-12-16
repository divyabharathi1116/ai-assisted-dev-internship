# What I Learned – Contributing to Open Source with AI

1. **Always check AI policies first:** Projects differ—`weecology/DeepForest` explicitly welcomes disclosed AI-assisted PRs in `CONTRIBUTING.md`, while other projects may restrict them.
2. **Read the actual source before planning edits:** Inspecting `src/deepforest/main.py` revealed both the `predict_file()` DataFrame gap and a stale `size:` docstring line.
3. **Never open unverified PRs:** Forking, discussing on the issue, running `pytest` + `pre-commit`, and disclosing AI usage build trust with maintainers.
