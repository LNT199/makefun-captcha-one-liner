#!/usr/bin/env python3
"""Write the Funniest CAPTCHA One-Liner entry to entry.txt.

The joke's mechanism: the CAPTCHA asks the solver to click traffic
lights, but the solver clicks their own reflection in a puddle instead.
The verification inverts the usual test — vanity, a flaw no bot would
have, becomes the proof of humanity.
"""

import os

ENTRY = "I asked for traffic lights. You clicked your own reflection in a puddle. Human confirmed — no bot is that vain."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
