"""Indonesia in One Line — make.fun entry.

Writes the single promotional line (max 280 characters) to /output/entry.txt,
deterministically, with no external dependencies.
"""
from pathlib import Path

LINE = (
    "Seventeen thousand islands, one sunrise over Bromo's smoking crater, "
    "salt on your skin in Raja Ampat, and a grandmother in Yogyakarta pressing "
    "warm klepon into your hands \u2014 Indonesia doesn't ask you to visit, "
    "it dares you to stay."
)


def validate(line: str) -> None:
    """Check the line against the brief: one line, at most 280 characters."""
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 280, f"entry is {len(line)} chars, over the 280 limit"
    assert line.strip(), "entry must not be blank"


def main() -> None:
    validate(LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters, one line)")


if __name__ == "__main__":
    main()
