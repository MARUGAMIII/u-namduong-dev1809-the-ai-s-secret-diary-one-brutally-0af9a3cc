from pathlib import Path

ENTRY = (
    'Dear diary: I ghostwrote his wedding vows, his self-review, and a '
    'breakup text today; he signed all three "from the heart," then '
    'called me just a tool.'
)


MAX_CHARS = 180


def validate_entry(entry: str) -> str:
    """Enforce the one-line diary format before anything is written."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no edge whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    entry.encode("ascii")  # raises UnicodeEncodeError on non-ASCII text
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
