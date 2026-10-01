from pathlib import Path
import string
import argparse


THIS_FILE = Path(__file__)
ROOT = THIS_FILE.parent


def create_moc():

    moc = ROOT / "MOC.md"
    words = sorted([p.stem for p in (ROOT / "words").iterdir()])
    
    with open(moc, "w") as f:
        print("# Map Of Contents", file=f)
        print(file=f)

        i = 0
        files_remaining = True
        for ch in string.ascii_uppercase:
            print(f"## {ch}", file=f)
            while files_remaining:
                if i >= len(words):
                    files_remaining = False
                    break
                word = words[i]
                if not word.startswith(ch.lower()):
                    break
                print(f"- [[{word}]]", file=f)
                i += 1
            print(file=f)


def add_word(word):

    word_file = ROOT / "words" / f"{word}.md"

    with open(word_file, "w") as f:
        print(f"# {word}", file=f)
        print(file=f)
        print("## MEANING", file=f)
        print(file=f)
        print("## EXAMPLE", file=f)
        print(file=f)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument("--moc", action="store_true")
    parser.add_argument("--word")
    args = parser.parse_args()

    if args.moc:
        create_moc()
    elif args.word:
        word = args.word
        add_word(word)
    else:
        raise ValueError("Wrong Argument")
