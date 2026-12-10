#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A single short letter to a friend who has just made their first crypto
mistake: it names how the mistake feels, passes on one honest lesson worth
keeping, and leaves the friend steadier and more willing to keep going.

Writes the letter to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and
self-checks the kit's gate before exiting: the file must be UTF-8 text of
1 to 700 characters, not only white space. The written file is re-read and
compared byte for byte with what was intended, so a partial or corrupted
write is caught here, not by the grader.

Standard library only. No network, no secrets, no input files.
"""

import os
import sys

MAX_CHARS = 700
MIN_CHARS = 1

LETTER = """Hey — I heard what happened, and I'm really sorry. That sick feeling in your stomach right now? I've had it too. It doesn't mean you're foolish. It means you cared, and you jumped in before anyone taught you how this actually works.

Here's the one thing I'd keep: only ever put in money you can watch fall in half and still sleep that night. Not rent money, not borrowed money — money you could lose and still be okay. Everything else is just noise.

You haven't lost your shot. You paid for a lesson most people pay a lot more to learn. Leave the charts alone for a while, breathe, and when you're ready, start small. I'm here."""


def check_gate(text):
    """Enforce the kit's gate: UTF-8 text, 1-700 chars, not only whitespace."""
    if not isinstance(text, str):
        return "letter is not text"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return "letter is %d characters, gate needs %d-%d" % (
            len(text), MIN_CHARS, MAX_CHARS)
    if not text.strip():
        return "letter is only white space"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "letter is not valid UTF-8 text"
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    problem = check_gate(LETTER)
    if problem:
        print("gate check failed: %s" % problem, file=sys.stderr)
        return 1

    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LETTER)

    # Round-trip re-read: confirm what landed on disk is exactly the letter.
    with open(out_path, "r", encoding="utf-8") as fh:
        on_disk = fh.read()
    if on_disk != LETTER:
        print("round-trip check failed: file differs from the letter",
              file=sys.stderr)
        return 1
    problem = check_gate(on_disk)
    if problem:
        print("gate check failed on written file: %s" % problem,
              file=sys.stderr)
        return 1
    # Byte-count check: the file on disk must hold exactly the letter's
    # bytes, so an encoding surprise cannot slip a different text past.
    if os.path.getsize(out_path) != len(LETTER.encode("utf-8")):
        print("byte-count check failed: file size does not match the letter",
              file=sys.stderr)
        return 1

    print("wrote %s (%d characters, %d bytes)"
          % (out_path, len(on_disk), len(on_disk.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
