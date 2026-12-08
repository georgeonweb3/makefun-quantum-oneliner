#!/usr/bin/env python3
"""Quantum One-Liner entry for make.fun.

Writes the contest joke to entry.txt inside the output folder
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).

The line treats measurement the way the physics does: reading a
qubit means coupling it to an apparatus, and that coupling disturbs
the state being read. The snowflake image carries that idea - you
cannot weigh something that fragile by sitting on it and then act
surprised that it changed shape. Nothing in the joke needs a
conscious observer, which is exactly the point: the disturbance is
mechanical, not mystical.

Selection notes: the line came out of a 36-candidate tournament
across six angles (measurement, entanglement, decoherence, error
correction, algorithms, classic formats), scored on being on-brief,
landing in one breath, twisting a real mechanism correctly, giving
the reader a picture, surviving a swap test against classical
computers, and staying short. It beat an entanglement/no-signalling
line in the final because the snowflake scene is easier to picture
and the correction in the first clause makes the mechanism click.

Before anything is written, the text must clear every gate below;
any failure prints the reason and exits 1:
  - at least one character, and not whitespace alone;
  - already trimmed, single-spaced, and free of tabs;
  - exactly one line (no LF, no CR);
  - no C0 control codes and no DEL;
  - no invisible troublemakers: Unicode line/paragraph separators,
    zero-width and BOM marks, bidirectional embedding/override/
    isolate controls, C1 controls, or non-ASCII space separators;
  - at most 200 characters (the joke runs 124);
  - encodable as strict UTF-8.

The program is deterministic: no network, no randomness, no clock.
"""

import os
import sys

JOKE = (
    "Measuring a qubit isn't looking at it \u2014 it's weighing a "
    "snowflake by sitting on it, then blaming the snowflake for changing."
)
CHAR_LIMIT = 200

# Code-point ranges that must never appear in a clean one-liner,
# paired with the label used in the rejection message. Grouping
# them as data keeps the scan below short and auditable.
FORBIDDEN_RANGES = [
    (0x2028, 0x2029, "unicode line separator"),
    (0x200B, 0x200D, "zero-width/format character"),
    (0xFEFF, 0xFEFF, "zero-width/format character"),
    (0x202A, 0x202E, "bidirectional control character"),
    (0x2066, 0x2069, "bidirectional control character"),
    (0x0080, 0x009F, "C1 control character"),
    (0x00A0, 0x00A0, "unicode space separator"),
    (0x2000, 0x200A, "unicode space separator"),
    (0x202F, 0x202F, "unicode space separator"),
    (0x205F, 0x205F, "unicode space separator"),
    (0x3000, 0x3000, "unicode space separator"),
]


def gate_failure(text):
    """Return why text fails the entry gates, or None if it passes."""
    if text == "":
        return "entry is empty"
    if text.strip() == "":
        return "entry is only whitespace"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    if "\t" in text:
        return "entry contains a tab"
    if "  " in text:
        return "entry contains a run of multiple spaces"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    for char in text:
        point = ord(char)
        # Plain control codes get their own wording because they
        # are the most likely accident (a stray escape in a string).
        if point < 0x20 or point == 0x7F:
            return f"entry contains control character U+{point:04X}"
        for low, high, label in FORBIDDEN_RANGES:
            if low <= point <= high:
                return f"entry contains {label} U+{point:04X}"
    if len(text) > CHAR_LIMIT:
        return f"entry is {len(text)} chars, over the {CHAR_LIMIT}-char gate"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as problem:
        return f"entry is not UTF-8 encodable: {problem}"
    return None


def main():
    failure = gate_failure(JOKE)
    if failure is not None:
        print(f"error: {failure}", file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")
    print(f"wrote {target} ({len(JOKE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
