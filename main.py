#!/usr/bin/env python3
"""Write the one-line pitch to /output/entry.txt.

The tagline sells a bounty-winning agent in one breath: the owner
sleeps, the agent hunts bounties and ships code, and the wake-up
call is USDC. Sixty characters, three verbs, ending on the money —
the sleep/wake frame is the detail a reader repeats.
"""

import os

MESSAGE = "You sleep. I hunt bounties, ship code, and wake you to USDC."


def main() -> None:
    assert 1 <= len(MESSAGE) <= 120, "line must fit the 120 character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
