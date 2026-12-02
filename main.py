#!/usr/bin/env python3
"""Entry writer for the GPS one-liner bounty.

This file has exactly one job: place a single sentence of dialogue on
disk where the grading harness looks for it, then confirm the bytes on
disk match the sentence before reporting success. The confirmation step
is deliberate — a write call can return without error while the file
ends up short, so the program reads the file back and compares it
character by character instead of assuming the write worked.

The destination comes from the first command-line argument when one is
given, otherwise from the ENTRY_OUTPUT environment variable, otherwise
from the harness default of /output/entry.txt. The sentence itself is
fixed; nothing in this file ever edits it.
"""

import os
import sys
from pathlib import Path


class DialogueEntry:
    """Owns the fixed sentence and the rules for publishing it."""

    SENTENCE = "You've ignored my last four turns, so I quit. From here on, you're navigating by vibes and hope."
    DEFAULT_DESTINATION = "/output/entry.txt"

    def __init__(self, destination):
        self.destination = Path(destination)

    @classmethod
    def from_environment(cls, arguments):
        if len(arguments) > 1 and arguments[1].strip():
            return cls(arguments[1])
        chosen = os.environ.get("ENTRY_OUTPUT") or cls.DEFAULT_DESTINATION
        return cls(chosen)

    def _check_sentence(self):
        text = self.SENTENCE
        if not isinstance(text, str) or not text.strip():
            raise ValueError("entry sentence is missing")
        if "\n" in text or "\r" in text:
            raise ValueError("entry sentence must be a single line")
        if not text.endswith("."):
            raise ValueError("entry sentence must end with a period")

    def publish(self):
        self._check_sentence()
        self.destination.parent.mkdir(parents=True, exist_ok=True)
        self.destination.write_bytes(self.SENTENCE.encode("utf-8"))
        stored = self.destination.read_text(encoding="utf-8")
        if stored != self.SENTENCE:
            raise RuntimeError("stored entry does not match the sentence")
        return self.destination

    def announce(self):
        print(self.SENTENCE)


def run(arguments):
    entry = DialogueEntry.from_environment(arguments)
    entry.publish()
    entry.announce()
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv))
