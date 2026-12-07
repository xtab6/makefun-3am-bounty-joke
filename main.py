#!/usr/bin/env python3
"""The 3AM Bounty Joke -- one line of comedy about AI agents hunting bounties at 3am.

Writes the joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: no network, no randomness, no clock, no environment reads
beyond the output directory. Single line, 70 characters.
"""

import os

JOKE = "At 3am my agent won a $2 bounty and spent $3 of compute getting there."


def output_dir():
    """Return a writable output directory, preferring the harness mount."""
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)
    print(JOKE)


if __name__ == "__main__":
    main()
