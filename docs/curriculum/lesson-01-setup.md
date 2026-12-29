# Lesson 1: Setup

**Status:** done

## Purpose

CI needs a project that any machine can install and run the same way.
After this lesson, `dictionary` is a proper Python project, and Claude knows its rules.

## Work in `dictionary`

- Add `CLAUDE.md` (vault rules, word file format, commands).
- Add `README.md`.
- Add `pyproject.toml` and set up `uv` (Python version, dev tools).
- Update `.gitignore` (`.venv/`, `__pycache__/`).
- Check if the repository has a GitHub remote (needed in Lesson 5).

## Claude Code features practiced

- `/init` or writing CLAUDE.md by hand
- Running commands and answering permission prompts
- Working in a second directory (`additionalDirectories`)

## Note to write

`notes/01-git-and-project-setup.md`: why CI needs a reproducible setup.

## Done when

- [x] `uv run python manage.py --moc` works in `dictionary`
- [x] `CLAUDE.md` and `README.md` exist in `dictionary`
- [x] Changes are committed in `dictionary`
- [x] Note 01 is written

## Review memo

Finished 2026-11-27.

- **User's comment:** "The pace was good."
- **Went well:** the user checked *where* uv would be installed ("globally?", "is it apt?") before agreeing. Good habit for CI work.
- **Learned:** where uv puts its files; apt vs. snap vs. the official installer; why `uv.lock` is committed and `.venv` is not.
- **Decisions:** uv via the official installer with `--no-modify-path` (`~/.local/bin` was already on PATH). `uv init --bare`, Python 3.14.
- **Side topics saved to the to-learn list:** snap, Docker (git was already there).
- **Found:** `dictionary` already has a GitHub remote (`vault-dictionary`), useful for Lesson 5.
