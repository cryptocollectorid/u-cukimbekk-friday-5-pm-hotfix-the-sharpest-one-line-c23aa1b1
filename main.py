#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line to <MAKEFUN_OUTPUT_DIR>/entry.txt: the git
commit subject you would send for a Friday 5 PM production hotfix.

The line names what broke (the Friday 5 PM deploy took checkout
down) and that it is fixed (the deploy is undone). The humour comes
from the hour itself -- a Friday 5 PM deploy -- not from a pun.

Standard library only, no network, deterministic: the output is a
constant, byte-identical on every run.
"""

import os
import sys

# The commit subject. 51 characters, one line, no trailing newline
# in the output file. Imperative mood, conventional-commit style.
COMMIT_MESSAGE = "hotfix: undo Friday 5 PM deploy that broke checkout"

# A real commit subject is a single line, short enough to read at a
# glance (the classic limit is 72 characters), and it says what
# changed without needing the body to explain it.
MAX_SUBJECT_LENGTH = 72


def validate_subject(subject):
    """Check the line works as a real git commit subject."""
    if not subject:
        raise ValueError("commit subject must not be empty")
    if "\n" in subject or "\r" in subject:
        raise ValueError("commit subject must be exactly one line")
    if len(subject) > MAX_SUBJECT_LENGTH:
        raise ValueError(
            "commit subject is %d characters, over the %d limit"
            % (len(subject), MAX_SUBJECT_LENGTH)
        )
    if subject != subject.strip():
        raise ValueError("commit subject must not start or end with space")
    if subject.endswith("."):
        raise ValueError("commit subject must not end with a period")
    if "broke" not in subject.lower():
        raise ValueError("commit subject must name what broke")
    if "undo" not in subject.lower():
        raise ValueError("commit subject must name the fix (undo)")
    return subject


def output_path():
    """Resolve the output file from the harness environment."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    subject = validate_subject(COMMIT_MESSAGE)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    # Write the line exactly, with no trailing newline, so the file
    # holds one line and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(subject)
    return 0


if __name__ == "__main__":
    sys.exit(main())
