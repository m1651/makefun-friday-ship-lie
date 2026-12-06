"""The Friday Ship Lie-Off.

Writes the single most convincing lie a developer tells themselves
right before shipping on a Friday to /output/entry.txt.

The line is exactly one line of 140 characters or fewer, plain UTF-8
text, no trailing newline games: the gate counts characters, so the
program checks the length before writing.
"""

LINE = (
    "The tests are green, the diff is tiny, and if it breaks over the "
    "weekend, Monday-me is basically a stranger who loves a mystery."
)


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > 140:
        raise SystemExit(f"entry line is {len(line)} characters, over 140")
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read it back: the gate counts exactly what is on disk, so confirm
    # the file holds the same single line before the run is done.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    if written != line + "\n":
        raise SystemExit("entry file does not match the line")


if __name__ == "__main__":
    main()
