"""Last Slice, One Line: one line in the voice of the last pizza slice.

The program writes a single line to /output/entry.txt. The line is spoken
by the last slice of pizza in the box that nobody took, with the setup and
the punch in the same breath. It is offline and deterministic: every run
writes the same bytes.
"""

import os

ENTRY = (
    "Last slice, 2:14 a.m.: Rian held his goal jeans beside my open box, "
    "got the zipper halfway, and shut my lid to earn the other half."
)


def check_entry(text: str) -> None:
    """Fail loudly if the entry would miss the platform gate.

    The gate wants UTF-8 text of 1 to 140 characters, not only white
    space. The task wants one line spoken by the last slice of pizza
    that nobody took, so the text must name that slice and stay a
    single line.
    """
    assert 1 <= len(text) <= 140, "entry length outside 1-140 characters"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry is not a single line"
    assert "last slice" in text.lower(), "entry never names the last slice"


def main() -> None:
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
