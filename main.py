"""Entry point: print the one-liner stored in entry.txt."""

from pathlib import Path


def main() -> None:
    text = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    print(text.strip())


if __name__ == "__main__":
    main()
