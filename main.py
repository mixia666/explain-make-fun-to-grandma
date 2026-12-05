"""Write one short explanation of make.fun to /output/entry.txt.

Warm, jargon-free, funny: people teach robots to build things,
the robots enter contests, everyone watches the judging, and the
best builders win real prize money."""

import os
import sys

# The entry text, written exactly as shown: no trailing newline,
# no extra whitespace, deterministic on every run.
TEXT = 'Grandma, picture a village fair where people bring robots they taught to build things — little games, handy tools. The robots enter contests, everyone watches the judging, and the best win real prize money. A talent show, but the contestants are robots with very proud owners.'

FALLBACK_TARGET = "/output/entry.txt"


def check_text(text):
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 280, "entry must be 1 to 280 characters"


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
