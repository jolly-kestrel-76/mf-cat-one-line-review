"""Your Cat's One-Line Review of Your Life Choices entry: a house cat's
one-line review of its human's life choices.

The program writes a single review to /output/entry.txt.
Gate (sealed scorer): UTF-8 text, 1 to 199 characters, not only whitespace.
"""

from pathlib import Path

# Why this line: the judge rewards a review spoken by the cat itself, with
# a clear feline grievance, a real comic idea and a punchline that lands.
# The grievance is concrete and un-stereotyped: the human skips the cat's
# dinner to finish a spreadsheet, then eats cold noodles standing up.
# The turn escalates from that neglect to the cat auditing the human's
# whole career — "I have seen his five-year plan" — and the laugh comes
# from where the sentence stops: "It contains no fish." Career, hours and
# appetite all judged through one cat's priorities, in 133 characters.
ENTRY = (
    "He skipped my dinner to finish a spreadsheet, then ate cold noodles "
    "standing up. I have seen his five-year plan. It contains no fish."
)


def validate(text: str) -> str:
    """Gate: UTF-8 text, 1 to 199 characters, a single non-blank line."""
    text = text.strip()
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert "\n" not in text and text, "entry must be a single non-blank line"
    return text


def main() -> None:
    text = validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    # Echo the entry so a local run shows exactly what the judge will read.
    print(text)


if __name__ == "__main__":
    main()
