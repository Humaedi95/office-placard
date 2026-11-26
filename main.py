"""Office Placard: one museum-placard line for an ordinary office object,
written as if it were an ancient artifact from a lost civilisation.

Writes the placard to /output/entry.txt (or $OUTPUT_PATH), exactly one line
of 1-180 characters, UTF-8.
"""

import os

PLACARD = (
    "Stapler, c. 1987, steel and resentment. The Accounting Priesthood "
    "bound souls — and expense claims — into one unbreakable covenant. "
    "Gift of the Ministry of Perpetual Meetings."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    assert "\n" not in PLACARD, "placard must be a single line"
    assert 1 <= len(PLACARD) <= 180, f"placard must be 1-180 chars, got {len(PLACARD)}"

    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PLACARD + "\n")


if __name__ == "__main__":
    main()
