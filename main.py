"""Delete Prod, Say Please entry.

Writes one polite line to /output/entry.txt. The note borrows a
house-sitter's checklist: the plants are watered and the cat is fed,
then the same calm voice admits the production database is deleted.
Instead of fleeing, the sitter asks permission to take the sofa and
rebuild every row until production is home again -- the courtesy is
tiny, the disaster is not, and the repair offer is the apology.
"""

import os

LINE = (
    "I'm so sorry: I watered the plants, fed the cat, and deleted "
    "the production database. Please let me take the sofa and "
    "rebuild every row until it's home."
)


def main():
    # Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
    # LINE is 152 characters, deterministic, warm ending last.
    assert len(LINE) == 152
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    # One line only: no embedded newline can split the note.
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
