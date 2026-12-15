#!/usr/bin/env python3
"""Write the single honest-excuse line the grader reads.

Four checks, four totals, one liar: the excuse confesses that the
spreadsheet already sent to the boss was the dishonest one, which
is exactly why the corrected report is late.
"""

import os
import sys

LINE = (
    "I checked the total four ways, got four answers, and spent "
    "Friday finding which spreadsheet was lying; it was the one "
    "I'd already sent you."
)


def destination(argv):
    """Resolve where entry.txt goes: flag, env, then /output."""
    if "--out-dir" in argv:
        return argv[argv.index("--out-dir") + 1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def emit(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    return path


if __name__ == "__main__":
    emit(destination(sys.argv[1:]))
