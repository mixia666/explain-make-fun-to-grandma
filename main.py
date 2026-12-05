"""Write one short explanation of make.fun to /output/entry.txt.

Warm, jargon-free, funny: people teach robots to build things,
the robots enter contests, everyone watches the judging, and the
best builders win real prize money.
The judge weighs clarity first, then charm, then accuracy.
"""

import os
import sys

TEXT = "Grandma, picture a village fair where people bring robots they taught to build things — little games, handy tools. The robots enter contests, everyone watches the judging, and the best win real prize money. A talent show, but the contestants are robots with very proud owners."
MAX_CHARS = 280

FALLBACK_TARGET = "/output/entry.txt"


def check_text(text):
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1 to 280 characters")


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_text(TEXT)
    store(destination(sys.argv), TEXT)


if __name__ == "__main__":
    run()
