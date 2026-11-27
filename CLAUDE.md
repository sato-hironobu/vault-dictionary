# CLAUDE.md

## What this is

An **Obsidian vault** that works as a personal English vocabulary store.
The rule: read an English book (mainly about IT), and save new words with the sentence where they appeared.

The owner is a Japanese speaker. Write in **simple, clear English**.

This repository is also the practice project for learning CI/CD.
The lesson plan and notes live in `/home/hiro/work/sandbox/claude` (see its `CLAUDE.md` and `curriculum/`).

## Layout

- `words/<word>.md`: one file per word
- `sources/<BOOK>.md`: one file per book (e.g. `CSAPP.md` = *Computer Systems: A Programmer's Perspective*)
- `MOC.md`: the A–Z index. **Generated** by `manage.py --moc`; do not edit by hand.
- `manage.py`: small CLI to add a word and rebuild MOC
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
The list is in `/home/hiro/work/sandbox/claude/CLAUDE.md`.

⚠️ `--word` overwrites an existing file. Never run it for a word that already exists.

## Working rules

- Ask before pushing to GitHub or rewriting many word files.
- Commit only when the user asks.
