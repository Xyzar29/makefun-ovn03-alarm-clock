#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — program/v1 entry.

Writes the one-line excuse an alarm clock gives for letting its owner
sleep in to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when
that variable is set). The line is a single line of plain UTF-8 text,
89 characters, inside the competition's 1-100 character gate.
"""

import os

LINE = "My battery died at 5:59. One minute. I held on all night just to quit at the finish line."

# The competition gate: entry.txt must be UTF-8 text of 1 to 100
# characters, not only white space, on a single line. Fail loudly here
# instead of shipping an entry the gate would refuse.
assert 1 <= len(LINE) <= 100, f"line is {len(LINE)} characters, gate needs 1-100"
assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        # Best effort: the grader may mount this directory owned by
        # another user, in which case chmod is refused and the existing
        # permissions already let the grader read it.
        os.chmod(out_dir, 0o755)
    except PermissionError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
