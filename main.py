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


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 280, f"entry is {len(LINE)} chars, over the 280 limit"
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
