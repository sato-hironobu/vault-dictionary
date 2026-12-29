# Lesson 4: Lint and hooks

**Status:** todo

## Purpose

Run the same checks locally that CI will run, so problems appear even before you push.
After this lesson, you know the difference between a local check and a CI check.

## Work in `dictionary`

- Add `ruff` (lint + format) to `pyproject.toml`.
- Add a Claude Code **hook**: run `ruff` after Claude edits a Python file.
- (Optional) Add a git `pre-commit` hook.

## Claude Code features practiced

- Hooks in `.claude/settings.json` (the `update-config` skill)

## Note to write

`notes/03-linting-and-hooks.md`: lint vs. format, local hooks vs. CI.

## Done when

- [ ] `uv run ruff check` and `uv run ruff format --check` pass
- [ ] The hook runs when Claude edits `manage.py`
- [ ] Note 03 is written

## Review memo

(write after the lesson)
