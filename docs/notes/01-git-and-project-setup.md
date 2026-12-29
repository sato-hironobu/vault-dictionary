# 01 Git and project setup

## Why CI needs a reproducible setup

A CI server is a **new, empty machine** every time. It knows nothing about your laptop.
So the project itself must say everything needed to run it:

| Question the CI server asks | Answered by |
|---|---|
| Which code? | **git**: the commit that was pushed |
| Which Python version? | `.python-version` (and `requires-python` in `pyproject.toml`) |
| Which packages? | `pyproject.toml` (what we want) + `uv.lock` (exact versions) |
| How do I install them? | one command: `uv sync` |
| How do I run it? | `uv run ...` (written in `README.md` / `CLAUDE.md`) |

If something is only on your laptop (a package you installed by hand, a setting in your shell),
CI fails with "it works on my machine". A reproducible setup removes this problem.

## What we did in `dictionary`

```bash
uv init --bare --name vault-dictionary --pin-python --python 3.14   # pyproject.toml + .python-version
uv sync                                                             # .venv + uv.lock
```

- `--bare`: only `pyproject.toml`, no sample `main.py`.
- `--pin-python`: also write `.python-version`.
- `.gitignore` got `.venv/` and `__pycache__/`: these are **made from** the files above, so we do not commit them.

## Commit it, or not?

| File | Commit? | Why |
|---|---|---|
| `pyproject.toml` | ✅ | what the project needs |
| `uv.lock` | ✅ | exact versions, so CI installs the same thing |
| `.python-version` | ✅ | same Python everywhere |
| `.venv/` | ❌ | can be rebuilt with `uv sync`; large and machine-specific |
| `__pycache__/` | ❌ | Python makes it automatically |

Rule of thumb: **commit the recipe, not the cooked meal.**

## Layers of isolation

```
your machine (Ubuntu)
└── your user (~/.local/bin/uv, ~/.cache/uv)
    └── one project (dictionary/.venv)   ← packages live here
```

CI adds one more layer on top: a fresh virtual machine for each run (see note 04).

## Also: CLAUDE.md as setup

`CLAUDE.md` is a setup file for Claude: rules, file format, commands.
Like `pyproject.toml` for Python, it lets a "new" Claude session work correctly from the start.
