#!/usr/bin/env python3
"""Write the one-line code-review sentence to the kit output path."""
from pathlib import Path

LINE = (
    "Great news: I simplified your 400 lines into one regex, and nobody "
    "alive can tell if it's wrong."
)
LIMIT = 280


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert LINE.strip() == LINE and "\n" not in LINE
    LINE.encode("utf-8")  # gate requires UTF-8 text
    target = Path("/output/entry.txt")
    if not target.parent.is_dir():
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
