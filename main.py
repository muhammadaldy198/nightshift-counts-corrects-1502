#!/usr/bin/env python3
"""Write the Nightshift tagline to /output/entry.txt."""

import os
# nightshift entry ready


TAGLINE = "Nightshift counts the real x402 agent-payments economy on-chain—and corrects itself in public."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
