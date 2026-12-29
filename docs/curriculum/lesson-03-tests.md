# Lesson 3: Tests

**Status:** todo

## Purpose

Tests are the heart of CI: CI only runs checks that you wrote.
After this lesson, you can write a test that shows a bug, then fix the bug.

## Work in `dictionary`

- Add `pytest` and a `tests/` folder.
- Bug #1: first write a **failing** test (a word file named `API.md`), then fix `create_moc`.
- Bug #2: write a test, then make `--word` refuse to overwrite (or ask for `--force`).
- Tests use a temporary folder, never the real `words/`.

## Claude Code features practiced

- The "test → fail → fix → pass" loop with Claude
- Asking Claude to explain a failing test

## Note to write

`notes/02-automated-tests.md`: what a test is, and why "red first" matters.

## Done when

- [ ] `uv run pytest` passes
- [ ] Bugs #1 and #2 each have a test
- [ ] Note 02 is written

## Review memo

(write after the lesson)
