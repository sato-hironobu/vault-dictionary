---
name: whatis
description: Write a gentle, concise introduction to a side topic (a tool or concept met during the lessons) into docs/aside/<topic>.md. Use only when the user runs /whatis.
argument-hint: <topic>
disable-model-invocation: true
---

# /whatis

Write a short, friendly introduction to **$ARGUMENTS** for the user.

## Who reads it

- A Japanese speaker. Use **simple, clear English**: short sentences, no slang.
- Knows Python well (`venv`, `pip`, `argparse`, and so on). Is learning CI/CD with Claude Code.
- This is a **side topic**, not the main subject of the lessons (CI/CD), so keep it short (about one screen).

## Steps

1. **Topic name.** Make a file name from `$ARGUMENTS`: lowercase, spaces become `-`
   (e.g. `GitHub Actions` → `github-actions`). If `$ARGUMENTS` is empty, ask which topic.
2. **Check for an existing page.** If `docs/aside/<name>.md` already exists, **do not overwrite it**.
   Summarize it in 2–3 lines and ask the user if they want to improve or extend it.
3. **Check the facts.** If you are not sure about details (commands, versions, behavior),
   check the official documentation with WebFetch or WebSearch. Do not guess.
4. **Write `docs/aside/<name>.md`** with the template below.
5. **Update the index.** Add a line to the "Pages" list in `docs/aside/README.md`, in alphabetical order:
   `- [<topic>](<name>.md): <the one-sentence answer>`
6. **Reply** in 2–3 lines: the one-sentence answer, and the file path. Do not paste the whole page.

## Template

```markdown
# What is <topic>?

> <One-sentence answer.>

## In short

<3–5 sentences. Explain any new term in the same sentence.>

## If you know <a familiar tool or idea>

<A small table or mapping that bridges from something the user already knows.
 Example for uv: venv + pip + pip-tools → uv.>

## Tiny example

<A few commands or lines, with one short comment each.>

## Where we use it

<Where it appears in our lessons, e.g. "Lesson 1: Setup (curriculum/lesson-01-setup.md)".
 If it is not in the lessons, say so in one line.>

## Learn more

- <Official documentation link>
```

## Rules

- Write only `docs/aside/<name>.md` and `docs/aside/README.md`. Do not change `docs/notes/` or `docs/curriculum/`.
- Gentle tone: no "simply" or "obviously". Explain the *why*, not only the *how*.
- Do not commit. The user commits when they want to.
