"""Write the fridge's 3am text to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "u up? fourth visit tonight. still just pickles, eggs, and hope. "
    "i checked with you every time."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
