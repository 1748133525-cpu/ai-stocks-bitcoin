"""Write one original funny line about AI stocks or Bitcoin, one year out."""

from pathlib import Path

ENTRY = (
    "One year out, AI stocks will quietly pay the rent while Bitcoin "
    "still kicks down the door at 3 a.m. yelling, 'We're rich! We're ruined!'"
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 180


def validate(entry: str) -> None:
    """Fail loudly if the entry would break the bounty rules."""
    assert entry == entry.strip(), "Entry must not have surrounding whitespace"
    assert 1 <= len(entry) <= MAX_CHARACTERS, (
        f"Entry is {len(entry)} characters; limit is {MAX_CHARACTERS}"
    )
    assert "\n" not in entry and "\r" not in entry, "Entry must be a single line"
    assert "  " not in entry, "Entry must use single spaces"
    assert entry.isascii() and entry.isprintable(), "Entry must be printable ASCII"


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Write to a sibling temp file and atomically replace the target,
    # so an interrupted run can never leave a truncated entry behind.
    temp_path = OUTPUT_PATH.with_suffix(".txt.tmp")
    temp_path.write_text(ENTRY + "\n", encoding="utf-8")
    temp_path.replace(OUTPUT_PATH)

    # Read back what was actually written and re-validate it, so a
    # truncated or altered file cannot pass unnoticed.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == ENTRY + "\n", "Written file does not match the entry"
    validate(written.rstrip("\n"))

    print(ENTRY)


if __name__ == "__main__":
    main()
