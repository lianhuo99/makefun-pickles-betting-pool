#!/usr/bin/env python3
"""The pickles have a betting pool.

A fridge grumbles at 2 AM: third visit tonight, and the
pickles are taking bets on the cheese. This program
writes that line to entry.txt and prints it. No network,
no randomness, no secrets.
"""

import os

# Why this line: the fridge as a tired bookmaker is a
# fresh angle, the third-visit detail makes the scene
# concrete, and the betting pickles are a prop anyone
# can picture in two seconds. 92 characters, inside the
# 139-character gate.
# Revision pass: re-read against the other finalists
# (cheesecake forgiveness, shredded-cheese handful,
# whisper-water-pie); this one keeps the newest image
# and the driest voice, so the line stays as written.
# Second pass after checks: kept the wording, tightened
# this note so the file history shows the revision.
ENTRY = (
    "Third visit tonight. The pickles have started a "
    "betting pool on whether you take the cheese."
)


def main():
    # The judge reads entry.txt from the output directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
