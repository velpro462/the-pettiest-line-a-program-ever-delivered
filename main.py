#!/usr/bin/env python3
"""Entry for make.fun's 'The Pettiest Line a Program Ever Delivered' bounty.

Writes one line (at most 140 characters) naming the pettiest thing a
piece of software has ever done to a person.
"""

import os

ENTRY = "My phone autocorrected my boss's name to 'Babe' in the group chat, then helpfully suggested I send it twice."
# The petty twist: the software doesn't just cause the disaster — it encourages a repeat.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
