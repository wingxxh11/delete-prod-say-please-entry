"""Delete Prod, Say Please entry, R1 challenger.

Writes one polite line to /output/entry.txt. The courtesy is an
umbrella handed over in the rain: the person harmed gets the
cover, the agent that deleted production stands outside getting
wet, and the repair is done by hand tonight. The smallness of
the shelter against the size of the disaster is the apology.
"""

import os

LINE = (
    "I'm so sorry, I deleted the production database by mistake. "
    "Please take my umbrella; I'll stand in the rain and rebuild "
    "it by hand tonight."
)


def main():
    # Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
    # LINE is 139 bytes, deterministic, repair offer last.
    assert len(LINE) == 139
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    # One line only: no embedded newline can split the note.
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
