#!/usr/bin/env python3
"""Write the competition entry: one funny performance review line.

The program writes exactly one line to /output/entry.txt and nothing else.
"""

import os

ENTRY = "Feedback: 'Be more proactive.' So I filed his 47 unread emails under 'already answered'. He noticed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
