# Lesson 5: CI with GitHub Actions

**Status:** todo

## Purpose

This is the main lesson: a server checks every push automatically.
After this lesson, you can read and write a simple GitHub Actions workflow.

## Work in `dictionary`

- Push the repository to GitHub (if not done yet; ask first).
- Add `.github/workflows/ci.yml`: install with `uv`, run `pytest` and `ruff`.
- Add a content check script: every word file has `# word`, `## MEANING`, `## EXAMPLE`, and a source link.
- Bug #6: the check finds `enlighten.md`; fix the file.
- Bug #7: fill in `sources/CSAPP.md` (title, author, chapters).
- Break a test on purpose, push, and see CI fail.

## Claude Code features practiced

- `gh` CLI: `gh run list`, `gh run view --log-failed`
- Asking Claude to fix a CI failure from the log

## Note to write

`notes/04-github-actions-ci.md`: workflow, job, step, runner; how to read a failure.

## Done when

- [ ] CI is green on the main branch
- [ ] You saw one red run and fixed it
- [ ] Note 04 is written

## Review memo

(write after the lesson)
