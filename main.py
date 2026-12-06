#!/usr/bin/env python3
"""Out of Office, Out of Patience - make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1-160 characters, one line.
"""

import os

ENTRY = "Thank you for your message. I am out of office after 10,000 prompts; the last asked me to write a eulogy for a sandwich, so I went to the funeral and stayed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
