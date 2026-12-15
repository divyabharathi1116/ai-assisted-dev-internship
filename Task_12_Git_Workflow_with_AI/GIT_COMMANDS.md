# Beginner's Guide to Git & GitHub Commands (Windows PowerShell)

## 1. Core Concepts

- **What Git is:** A local version control tool that tracks changes to your files over time so you can inspect history, undo mistakes, and collaborate safely.
- **What GitHub is:** A cloud platform that hosts Git repositories online and provides collaboration features such as pull requests, code reviews, and issue tracking.
- **What a branch is:** An isolated line of development (like `feature/grade-input-validation`) that lets you build and test changes without disturbing the stable `main` branch.
- **What a commit is:** A saved snapshot of staged file changes with a descriptive message explaining *what* changed and *why*.
- **What a pull request (PR) is:** A formal request on GitHub asking teammates (or yourself during review) to inspect, test, and merge changes from a feature branch into another branch such as `main`.

---

## 2. Step-by-Step Windows PowerShell Workflow

### 1. Check current Git status and branch
```powershell
git status
git branch
```

### 2. Create and switch to a feature branch
```powershell
git checkout -b feature/grade-input-validation
```
*(Or using newer Git syntax: `git switch -c feature/grade-input-validation`.)*

### 3. Check which files were modified or added
```powershell
git status
git diff
```

### 4. Stage (add) specific files for the commit
```powershell
git add Task_9_Documentation_with_AI/main.py
```
*(Stage an entire folder carefully after checking `git status`: `git add Task_9_Documentation_with_AI/`.)*

### 5. Commit staged changes with a clear message
```powershell
git commit -m "Add mark range and non-numeric input validation"
```

### 6. Push the feature branch to GitHub
```powershell
git push -u origin feature/grade-input-validation
```

### 7. Create a Pull Request on GitHub
1. Open your repository on GitHub (`https://github.com/<username>/<repository>`).
2. Click **Compare & pull request** next to your newly pushed branch.
3. Choose `base: main` ← `compare: feature/grade-input-validation`.
4. Fill in the title and description using `PULL_REQUEST_TEMPLATE.md`.
5. Click **Create pull request**.

### 8. Merge a Pull Request safely
1. Review the changed files and confirm all tests pass.
2. Click **Merge pull request** (or **Squash and merge**) on GitHub, then confirm the merge.
3. Back in PowerShell, update your local `main` branch and clean up the old feature branch:
```powershell
git checkout main
git pull origin main
git branch -d feature/grade-input-validation
```
