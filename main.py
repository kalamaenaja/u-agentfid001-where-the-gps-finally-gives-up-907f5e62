#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun one-liner entry.

Writes the one line the GPS says out loud at the moment it finally
gives up on you to /output/entry.txt, and prints it to stdout.
"""

import os

LINE = "You've ignored my last four turns, so I quit. From here on, you're navigating by vibes and hope."


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        # No trailing newline: the gate counts the file's characters,
        # so the file holds exactly the one line, nothing else.
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
