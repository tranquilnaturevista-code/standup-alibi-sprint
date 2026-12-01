#!/usr/bin/env python3
"""Standup Alibi Sprint — entry program.

Writes one hand-written excuse line to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt``). The line is fixed: it never changes
between runs. The joke is a double twist with a concrete payoff:
the neighbour's parrot does not merely interrupt the morning — it
learns the speaker's voice, joins the standup call as them, and
then gets promoted, so the person who missed the meeting is now
outranked by a bird. It names the standup directly, lands in one
breath, and avoids the hundred-times excuses (alarm, traffic, cat
on keyboard, bad wifi, dentist). This program keeps the joke
deterministic on purpose: one fixed line, no random pick, no
template slot, so every run produces the same excuse. Before
writing, the program checks the line against the competition
gate — UTF-8 text of 1-180 characters, not only whitespace, all
on one line — and refuses to write it unless the gate passes.
"""

import os
import sys

EXCUSE = (
    "Sorry I missed standup \u2014 my neighbour's parrot learned my "
    "voice, joined the call as me, and got promoted."
)

GATE_MIN = 1
GATE_MAX = 180

# The output filename is a constant so the write step and the
# verification step below can never disagree about which file
# holds the entry; both build their path from this one name.
OUTPUT_FILENAME = "entry.txt"


def entry_stats(text):
    """Return (characters, bytes) of `text` encoded as UTF-8."""
    return len(text), len(text.encode("utf-8"))


def gate_problems(text):
    """Return a list of every way `text` breaks the gate ([] = pass).

    The checks run in a fixed order — blank first, then length,
    then line breaks — so the earliest failure is reported first
    and a caller reading the list sees problems in that sequence.
    """
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    # The gate counts characters, not bytes: a multibyte UTF-8
    # character still counts as one character toward the limit.
    length = len(text)
    if length < GATE_MIN or length > GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (length, GATE_MIN, GATE_MAX)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    return problems


def report(problems, where=""):
    """Print each gate problem to stderr; return exit code 1."""
    for problem in problems:
        print("gate failure%s: %s" % (where, problem), file=sys.stderr)
    return 1


def write_entry():
    """Gate, write, and re-verify the excuse; 0 on success.

    The write and the read-back both go through OUTPUT_FILENAME,
    so the file verified on disk is exactly the file just written.
    """
    problems = gate_problems(EXCUSE)
    if problems:
        return report(problems)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)

    # Verify what actually landed on disk: read it back and run the
    # gate over it again, so a write glitch cannot slip through.
    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != EXCUSE:
        print("entry on disk differs from the excuse", file=sys.stderr)
        return 1
    problems = gate_problems(on_disk)
    if problems:
        return report(problems, " on disk")

    chars, nbytes = entry_stats(on_disk)
    print("Wrote entry.txt: %d characters (%d bytes)" % (chars, nbytes))
    return 0


if __name__ == "__main__":
    sys.exit(write_entry())
