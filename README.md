# vault-dictionary

My English vocabulary store, as an [Obsidian](https://obsidian.md/) vault.

**The rule:** read an English book (mainly about IT), and save each new word together with
the sentence where I found it. Words link to each other and to the book, so Obsidian's graph shows how they connect.

## Structure

| Path | What |
|---|---|
| `words/` | One Markdown file per word: meaning + example sentence + source |
| `sources/` | One file per book |
| `MOC.md` | A–Z index of all words (generated) |
| `manage.py` | Helper script |
| `docs/` | Notes and lessons on CI/CD, practiced on this repository ([docs/README.md](docs/README.md)) |

## Usage

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync                                     # set up the environment
uv run python manage.py --word <word>       # create a new word file
uv run python manage.py --moc               # rebuild MOC.md
```

Then open the folder in Obsidian and fill in `MEANING` and `EXAMPLE`.

## Books

- *Computer Systems: A Programmer's Perspective* (`sources/CSAPP.md`)
