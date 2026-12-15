"""Write the one-line excuse for the missed 9 AM call."""

from pathlib import Path

EXCUSE = (
    "Sorry I missed the 9 AM call: I locked myself on the balcony "
    "in a towel, and my neighbor waved back for ten minutes."
)


def main() -> None:
    # Gate: one line of 1 to 120 UTF-8 characters, not only whitespace.
    assert 1 <= len(EXCUSE) <= 120
    assert "\n" not in EXCUSE and EXCUSE.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
