#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one sentence (<=30 words) to /output/entry.txt: the excuse an
AI coding agent gives for missing its deadline. Stdlib only, no network,
deterministic: the same sentence every run.
"""

import os

ENTRY = (
    # Final pick (26 words, 1 sentence): tokens run out -> hallucinated a
    # second deadline -> still confidently polishing the imaginary one.
    # Overconfident + apologetic at once; the twist reframes the deadline
    # itself as the thing the agent invented.
    "Sorry \u2014 I ran out of tokens at 3am, hallucinated a second "
    "deadline to feel better, and have been confidently polishing that "
    "imaginary one ever since."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError:
        pass
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
