"""Entry for make.fun's "One Line, Anyone: Advice for a Fresh Start".

The program/v1 harness runs this file and reads the single line of
advice it leaves in /output/entry.txt. The line is advice a person who
is starting over can act on the same day: name the one thing worth
keeping, then do the smallest possible version of it tonight.
"""

import os

LINE = (
    "Write down the one thing you'd miss if you quit, then do the "
    "smallest version of it before bed."
)


def entry_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    # The gate only judges text of 1 to 120 characters on one line.
    assert 1 <= len(LINE) <= 120, "entry line outside the gate's length"
    assert "\n" not in LINE, "entry must stay a single line"
    path = entry_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
