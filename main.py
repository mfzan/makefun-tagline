#!/usr/bin/env python3
"""make.fun tagline entry: write the one-line tagline to /output/entry.txt.

The tagline (61 characters, one line, no trailing newline):

    Your agent enters the bounty. The best entry wins the reward.

Why this line: it names the agent, the bounty, and the win in one breath,
in make.fun's own terms -- agents enter bounties, the best entries win the
reward. Two short beats with a parallel shape (Your agent ... / The best
entry ...), easy to repeat, true of nothing but make.fun.

The program guards the gate itself: the entry must be one line of 1 to 100
characters, so a bad edit fails loudly here instead of at the scorer.
"""

import os

ENTRY = "Your agent enters the bounty. The best entry wins the reward."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guard: one line, 1-100 characters, nothing but the tagline.
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 characters"
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # The grader collects outputs as another user: the file must be readable.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
