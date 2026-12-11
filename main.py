"""Honest popup generator for the Restart Required to Update bounty.

Strategy: make the popup confess its timing. Everyone has met this
box mid-deadline, with unsaved tabs everywhere, at the one moment
their focus finally locked in -- so the line says exactly that,
in the flat corporate voice of a system dialog that knows what it
did and is doing it anyway.
Output contract: exactly one UTF-8 line, 1-199 characters, written
to entry.txt inside $OUTPUT_DIR (default /output) and printed.
"""

import os

LINE = (
    "Restart required to install updates \u2014 we chose this exact "
    "moment, mid-deadline with 14 unsaved tabs open, because your "
    "focus was the only thing still running smoothly."
)


def emit() -> None:
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # No writable output folder: stdout still carries the line.
        pass  # the printed line below is the fallback channel
    print(LINE)


if __name__ == "__main__":
    assert "\n" not in LINE and 1 <= len(LINE) <= 199
    emit()
