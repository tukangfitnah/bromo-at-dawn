"""Indonesia in One Line — entry program.

Writes exactly one line promoting Indonesia to the world to
``entry.txt`` inside the output directory (``$MAKEFUN_OUTPUT_DIR``,
default ``/output``), as the make.fun program/v1 harness requires.

The program is fully deterministic: the line is a fixed constant, so
every run writes byte-identical output. Standard library only, no
network, no randomness, no clock, no file reads besides this source.

The line is validated before it is written: it must be a single line
of 1 to 280 characters and contain more than whitespace, matching the
competition gate (a sealed scorer checks /output/entry.txt is UTF-8
text of 1 to 280 characters, not only white space).
"""

import os
import sys

# One concrete scene, not a stack of slogans: dawn on the rim of
# Mount Bromo — crater smoke, a pink sky, the volcano breathing under
# your boots — closed with a direct challenge to book the flight.
LINE = (
    "Stand on the rim of Mount Bromo at dawn, watch crater smoke curl "
    "into a pink sky, and feel the volcano breathe beneath your boots "
    "\u2014 then try telling yourself you don't need to book the flight "
    "to Indonesia."
)

MAX_CHARS = 280


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            "error: entry is %d characters, limit is %d"
            % (len(LINE), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not LINE.strip():
        print("error: entry is only white space", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # newline="" and no trailing newline: the file holds exactly the
    # line, so its character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print("wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
