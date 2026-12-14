"""Pocket Sunshine Day -- a tiny holiday for a mid-December Monday.

Three candidates were weighed for today, Monday 14 December 2026:

1. Second-Chair Day -- set an extra napkin at lunch and tell the empty
   chair the best small thing that happened this week. Warm, but it
   leans a little melancholy for a Monday.
2. Loud Socks Monday -- wear your most ridiculous socks under your most
   serious outfit. Genuinely doable, but silly socks are a well-worn
   joke and the name does not stick.
3. Pocket Sunshine Day -- warm a clementine in your pocket, then give
   the warmth away. A clementine is December in fruit form, the ritual
   is small enough to finish before lunch, and handing somebody a
   pocket-warmed piece of sunshine is the kind of gentle absurdity a
   grey Monday deserves.

The third one wins on charm and originality, so it is the holiday this
program declares. The whole entry -- name plus celebration -- must fit
in 140 characters on a single line, and this module checks that itself
before writing anything, so a careless future edit fails loudly here
instead of quietly producing an invalid entry.
"""

import os

# The holiday, in two parts so the name and the ritual can be tuned
# independently while the assembled line stays easy to measure.
HOLIDAY_NAME = "Pocket Sunshine Day"
CELEBRATION = (
    "carry a clementine in your pocket till it's warm, "
    "then hand your pocket-sun to someone with cold hands"
)

MAX_CHARS = 140


def build_line() -> str:
    """Assemble the one-line holiday: 'Name: how to celebrate it.'"""
    return f"{HOLIDAY_NAME}: {CELEBRATION}."


def check_line(line: str) -> None:
    """Refuse to ship a line the gate would reject.

    The gate wants UTF-8 text of 1 to 140 characters, not only white
    space. One line means no stray newlines sneaking in either.
    """
    if not line.strip():
        raise ValueError("the holiday vanished: entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("a tiny holiday fits on one line, not two")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; the limit is {MAX_CHARS}"
        )


def output_path() -> str:
    """Where entry.txt belongs.

    The grader mounts /output; ENTRY_OUTPUT_DIR exists only so the
    program can be exercised locally without touching that mount.
    """
    directory = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def write_entry(line: str) -> str:
    """Write the holiday to entry.txt and return the path used.

    exist_ok makedirs is safe whether or not the grader pre-created
    /output; the directory itself is never chmodded, moved or removed
    (it may be a mount owned by someone else) -- only the file we
    create gets its permissions set, to plain readable 0644.
    """
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    line = build_line()
    check_line(line)
    write_entry(line)


if __name__ == "__main__":
    main()
