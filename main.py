"""Write the entry line to /output/entry.txt."""

# One small act of digital treachery, delivered in a single line.
from pathlib import Path

LINE = (
    "Face unlock opened instantly for my brother, "
    "then demanded my fingerprint to prove I was me."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
