"""Indonesia in One Line — make.fun entry (v3).

Writes the single promotional line (max 280 characters) to /output/entry.txt,
deterministically, with no external dependencies.

v3 design (judge brief, criteria in order): one concrete scene, not a stack —
dawn on Bromo, crater smoke below your boots, the valley turning gold — then
an explicit booking push ("Book the flight"). 174 characters, 56 shorter
than v2, so it also wins the byte tie-break on an exact rate tie.
"""
from pathlib import Path

LINE = (
    "At dawn on Bromo, the crater smokes below your boots and the whole "
    "valley turns gold \u2014 Indonesia is the morning you will measure "
    "every other morning against. Book the flight."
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
