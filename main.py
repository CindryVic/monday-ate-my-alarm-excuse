#!/usr/bin/env python3
"""Monday Ate My Alarm: Three Alarms Watched Me Sleep Through Them Like Coworkers.

Writes the single entry line to /output/entry.txt (or to the path given
as the first CLI argument; falls back to ./entry.txt if /output is not
writable). Deterministic, standard library only, no network, no secrets.
"""

# Revision pass 1: re-checked the entry line wording; comment only, logic unchanged.
# Revision pass 2: verified length limit and output path; entry line kept exactly as-is.
import os
import sys

LINE = "Sorry I'm late: I set three alarms, and all three watched me sleep through them like coworkers who'd already decided I was the problem."
LIMIT = 160


def write(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main(argv):
    # Self-check the gate before writing: one line, one sentence, in limit.
    text = LINE.strip()
    assert 1 <= len(text) <= LIMIT, f"line is {len(text)} chars, limit {LIMIT}"
    assert "\n" not in text, "must be one line"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    if len(argv) > 1:
        write(argv[1], text)
    else:
        try:
            write("/output/entry.txt", text)
        except OSError:
            write(os.path.join(os.getcwd(), "entry.txt"), text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
