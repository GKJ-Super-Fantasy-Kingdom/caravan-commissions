# Conventional Commits

Use a lowercase type and an optional component scope for new commit subjects and pull request titles. Examples include `fix(ui): restore selection`, `test: cover both kingdoms`, and `chore(release): prepare the release`. [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)

To opt in locally, inspect `git config --show-origin --get core.hooksPath` and the existing hooks first. If your checkout has no hook setup, enable the bundled hook from the repository root with Python 3 available.

```powershell
git config --local core.hooksPath .githooks
```

The hook accepts a standard merge subject during an actual merge and a local autosquash subject with a valid target. Finish autosquash before landing the changes. The subject check is also available directly as `python tools/check_commit_subject.py subject "fix(ui): restore selection"`.

The advisory **Check PR title** job runs for pull requests into `main`, including title edits. GitHub can display both runs after an edit on the same commit. Use the latest result for the current title. Preserve existing commit history and release tags.
