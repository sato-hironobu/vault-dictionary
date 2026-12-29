# What is uv?

> uv is one fast tool that does the jobs of `venv`, `pip`, and more, for a Python project.

## In short

uv is a Python package and project manager made by Astral, the company behind `ruff`. It is written in Rust, so it is very fast.
It creates the virtual environment (the `.venv` folder) for you and installs packages into it.
It also writes a **lock file** (`uv.lock`). This file records the exact version of every package, so every machine installs the same thing.
This matters for CI: the CI server gets the same environment as your laptop.

## If you know venv + pip

| What you do now | With uv |
|---|---|
| `python -m venv .venv` + `source .venv/bin/activate` | Not needed. uv makes `.venv` and uses it for you |
| `pip install requests` + edit `requirements.txt` | `uv add requests` (updates `pyproject.toml` and `uv.lock`) |
| `pip install -r requirements.txt` | `uv sync` |
| `python manage.py` (inside the activated venv) | `uv run python manage.py` |
| Install another Python version (pyenv, etc.) | `uv python install 3.12` |
| `pipx run ruff` (run a tool once) | `uvx ruff` |

## Tiny example

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh   # install uv (once)
uv init                    # make pyproject.toml in the current folder
uv add --dev pytest        # add a development-only package
uv sync                    # create .venv and install everything from uv.lock
uv run pytest              # run a command inside .venv
```

## Where we use it

Lesson 1: Setup (`curriculum/lesson-01-setup.md`). We set up `dictionary` with uv.
In Lesson 5, CI runs `uv sync` and `uv run pytest`.
uv was installed in Lesson 1, with the official installer.

## Learn more

- https://docs.astral.sh/uv/
