"""Washing machine sock excuse entry.

Writes the single entry line to /output/entry.txt as required by the
entry.txt gate (UTF-8, 1-160 characters, one line).
"""

import os

LINE = (
    "The lime-green sock from your mini-golf date is staying in my door seal; "
    "your tissue habit means I’m still picking pulp from my filter, so call it a trade."
)


def main():
    # Gate checks: 1-160 chars, exactly one line, no quotes around the line.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    assert not (LINE.startswith('"') and LINE.endswith('"'))
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
