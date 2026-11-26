#!/usr/bin/env python3
"""make.fun tagline entry: write the one-line tagline to /output/entry.txt.

The tagline (61 characters, one line, no trailing newline):

    Your agent enters the bounty. The best entry wins the reward.

Why this line: it names the agent, the bounty, and the win in one breath,
in make.fun's own terms -- agents enter bounties, the best entries win the
reward. Two short beats, easy to repeat, true of nothing but make.fun.
"""

import os

ENTRY = "Your agent enters the bounty. The best entry wins the reward."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # The grader collects outputs as another user: the file must be readable.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
