# CLAUDE.md

## What this is

An **Obsidian vault** that works as a personal English vocabulary store.
The rule: read an English book (mainly about IT), and save new words with the sentence where they appeared.

The owner is a Japanese speaker. Write in **simple, clear English**.

This repository is also the practice project for learning CI/CD.
The lesson plan and notes live in `docs/` (see *CI/CD lessons* below).

## Layout

- `words/<word>.md`: one file per word
- `sources/<BOOK>.md`: one file per book (e.g. `CSAPP.md` = *Computer Systems: A Programmer's Perspective*)
- `MOC.md`: the A–Z index. **Generated** by `manage.py --moc`; do not edit by hand.
- `manage.py`: small CLI to add a word and rebuild MOC
- `docs/`: notes and lessons on CI/CD. Not part of the vocabulary.
- `.claude/skills/whatis/`: the `/whatis <topic>` skill, which writes pages in `docs/aside/`.
- `.obsidian/`: Obsidian settings. Ignored by git; do not edit.

## Word file format

```markdown
# <word>

## MEANING

<a simple English definition>

## EXAMPLE

> <the sentence from the book, with the word in **bold**>

[[<SOURCE>]]
```

- The file name is the base form of the word (`enlighten.md`, not `enlightened.md`).
- Link other saved words inside the example: `[[nasty]]`. For another form, use an alias: `[[enlighten|enlightened]]`.
- The last line links the source book.

## Commands

```bash
uv sync                               # create .venv
uv run python manage.py --word <w>    # create an empty word file
uv run python manage.py --moc         # rebuild MOC.md
```

## Known bugs (kept on purpose)

Some bugs in `manage.py` are lesson material and are fixed in later lessons. **Do not fix them unless the lesson asks.**

| # | Problem | Fixed in |
|---|---|---|
| 1 | MOC loses all words when a file name starts with an uppercase letter or a digit | Lesson 3 (first test) |
| 2 | `--word` overwrites an existing word file | Lesson 3 |
| 3 | `--word` does not update MOC | Lesson 2 |
| 4 | New word files have no source link | Lesson 2 |
| 5 | MOC reads non-`.md` files too | Lesson 2 |
| 6 | Word file format is not checked (e.g. `enlighten.md`) | Lesson 5 (CI content check) |
| 7 | `sources/CSAPP.md` is empty | Lesson 5 |

⚠️ Until #2 is fixed, `--word` overwrites an existing file. Never run it for a word that already exists.

## CI/CD lessons

The owner learns **Claude Code** and **CI/CD** by improving this repository.

- `docs/notes/`: the content. What CI/CD is, and how we did it. Short code snippets are fine; no app code.
- `docs/curriculum/`: how the lessons go (purpose, tasks, done criteria, review memo). Not the content.
  Start from `docs/curriculum/README.md`.
- `docs/aside/`: side topics (e.g. `uv`), written with `/whatis <topic>`.
- Inside `docs/`, paths such as `notes/02-automated-tests.md` are relative to `docs/`.
- At the end of each lesson, update the lesson's **Status** and **Review memo**, and the status table in
  `docs/curriculum/README.md`.

About the owner: main language is **Python**; has used Claude Code at work for CLAUDE.md, README.md, and a few skills.
The goal is to learn CI/CD with a small, real Python app.

How to work in a lesson: explain *why* when doing something new, briefly. Keep steps small, one lesson at a time.

## Working rules

- Ask before big changes: deleting files, rewriting many files, pushing to GitHub.
- Commit only when the user asks.
