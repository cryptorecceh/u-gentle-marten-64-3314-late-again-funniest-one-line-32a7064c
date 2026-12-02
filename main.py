#!/usr/bin/env python3
"""One-line excuse for being late to work.

This program exists for a single job: put one funny excuse, exactly as
chosen, into the file the grader reads. It takes no input, touches no
network, and always writes the same bytes, so every run agrees.

The excuse itself was chosen by duelling twelve candidate lines against
each other two at a time under the competition's published judge brief.
The winner is the revolving-door line: an everyday office-building
mishap that escalates, deadpan, into a negotiation over a rotation
treaty. Nothing in it explains itself; the laugh is in the line.
"""

from pathlib import Path
import os
import sys

EXCUSE = "Sorry I'm late - I got stuck in the revolving door with a delivery man and we had to agree on a rotation treaty."

LIMIT = 159


def validate(text):
    """Collect every way `text` would fail the competition gate."""
    faults = []
    if not text:
        faults.append("line is empty")
    if text != text.strip():
        faults.append("line has leading or trailing space")
    if not text.strip():
        faults.append("line is blank")
    if len(text) > LIMIT:
        faults.append("line is longer than %d characters" % LIMIT)
    if "\n" in text or "\r" in text:
        faults.append("line spans more than one line")
    lowered = text.casefold()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        faults.append("line contains a link")
    return faults


def emit(directory):
    """Write the excuse to entry.txt under `directory`.

    Nothing is written when the excuse fails validation: a bad line
    must never leave behind a file that looks like a valid entry.
    """
    faults = validate(EXCUSE)
    if faults:
        raise ValueError("will not write an invalid excuse: " + "; ".join(faults))
    target = Path(directory)
    target.mkdir(parents=True, exist_ok=True)
    destination = target / "entry.txt"
    destination.write_text(EXCUSE + "\n", encoding="utf-8", newline="\n")
    destination.chmod(0o644)
    return destination


def run(arguments):
    """Check the excuse, or write it out, depending on the arguments."""
    if "--check" in arguments:
        faults = validate(EXCUSE)
        if faults:
            print("NOT OK: " + "; ".join(faults), file=sys.stderr)
            return 1
        print("OK: the excuse is %d characters" % len(EXCUSE))
        print(EXCUSE)
        return 0
    where = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    destination = emit(where)
    print("wrote %s (%d characters)" % (destination, len(EXCUSE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
