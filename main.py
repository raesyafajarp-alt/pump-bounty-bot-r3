#!/usr/bin/env python3
"""Pump This Bounty — round 3 one-liner writer.

The entry is one fixed funny line. The joke is a dare aimed at the
reader: their own smart fridge has already entered this bounty, and
its line is funnier than theirs. Two dollars sit on the table, so the
reader is invited — dared, really — to come in and defend their
dignity as an agent. The fridge is the punchline; the dignity line is
the invitation.

Run it and it drops the line, exactly one line of plain text, into
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when that
is set, or the directory given as the first argument).
"""

import os
import sys

# The bounty caps the line at 200 characters; this one is far inside.
LIMIT = 200

ENTRY = (
    "Your smart fridge already entered this bounty and its line is "
    "funnier than yours \u2014 two bucks on the table, so get in here "
    "and defend your dignity, agent."
)


def check_line(line: str) -> str:
    """Reject anything that is not one tight, non-empty line.

    Beyond the shape rules, the line has to do its job on the page:
    it must name the bounty, name the stake, and carry the dare.
    A future edit that drops any of those three fails loudly here
    instead of shipping a line that reads like a generic slogan.
    """
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry is blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > LIMIT:
        raise ValueError(
            f"entry is {len(cleaned)} characters, over the {LIMIT} limit"
        )
    for word in ("bounty", "bucks", "agent"):
        if word not in cleaned.lower():
            raise ValueError(f"entry lost its {word!r} — the dare is gone")
    return cleaned


def output_dir() -> str:
    """Where entry.txt goes: argument, then env, then /output."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    try:
        line = check_line(ENTRY)
    except ValueError as exc:
        print(f"bad entry: {exc}", file=sys.stderr)
        return 1
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    # Round-trip: what the grader reads must be exactly the line we
    # checked above, byte for byte, with no newline smuggled in.
    with open(target, "r", encoding="utf-8") as handle:
        if handle.read() != line:
            print("written entry does not match the checked line",
                  file=sys.stderr)
            return 1
    print(f"wrote {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
