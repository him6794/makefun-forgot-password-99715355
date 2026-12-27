#!/usr/bin/env python3
"""One-line excuse for forgetting a password again. Gate: UTF-8 text of
1 to 140 characters, not only whitespace, one line.
"""
import os

_OUT_NAME = "entry.txt"

# Split the single line into setup + punchline for readability;
# concatenation reproduces the original line byte-for-byte.
_SETUP = (
    "It's not forgotten, it's on strike: after 47 \"reset password\" emails, "
)
_PUNCHLINE = "my password decided I'd clearly forgotten it on purpose."
LINE = _SETUP + _PUNCHLINE


def _validate_line() -> None:
    """Guard the gate before writing: one non-blank line, at most 140 chars."""
    if "\n" in LINE or not LINE.strip() or len(LINE) > 140:
        raise ValueError("entry line must be a single non-blank line of at most 140 characters")


def main() -> None:
    _validate_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, _OUT_NAME), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
