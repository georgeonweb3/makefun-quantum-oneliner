#!/usr/bin/env python3
"""Quantum One-Liner: The Joke Contest - make.fun entry.

Writes one single-line joke about quantum computers to entry.txt in
the output directory ($MAKEFUN_OUTPUT_DIR, else /output).

The joke: measuring a qubit is not a passive look. A measurement
couples the qubit to an apparatus and disturbs the very state it
reads, so the line pictures it as weighing a snowflake by sitting
on it, then blaming the snowflake for changing. The correct
mechanism - measurement as physical disturbance, not conscious
observation - is the punchline, and the snowflake scene makes it
land in one breath.

Why this line (thesis-first, 36-candidate tournament): it names a
brief topic (measurement), lands on first read through one pictured
scene, twists the real mechanism correctly, and fails the swap
test - weighing by sitting on it only bites where measurement
changes the state, which no classical computer does.

Gates enforced before writing (all must pass, else exit 1):
  * non-empty and not only whitespace;
  * strict whitespace: no leading/trailing whitespace, no tabs, no
    runs of multiple spaces - the entry is exactly one clean line;
  * single line: no newline or carriage return anywhere;
  * no control characters (C0 controls or DEL);
  * no Unicode line/paragraph separators (U+2028/U+2029), zero-width
    or format characters (U+200B-U+200D, U+FEFF), bidirectional
    controls (U+202A-U+202E, U+2066-U+2069), C1 controls
    (U+0080-U+009F), or Unicode space separators (U+00A0, U+2000-
    U+200A, U+202F, U+205F, U+3000) - invisible padding, visual
    line breaks, and text-direction spoofing the plain newline
    check would miss;
  * at most 200 characters (conservative one-liner envelope; the
    joke itself is 124);
  * UTF-8 encodable (strict encode, surrogates rejected).

Deterministic: no network, no randomness, no clock.
"""

import os
import sys

LINE = (
    "Measuring a qubit isn't looking at it \u2014 it's weighing a "
    "snowflake by sitting on it, then blaming the snowflake for changing."
)
MAX_CHARS = 200


def validate(line):
    """Return an error message if line breaks a gate, else None."""
    if not line:
        return "entry is empty"
    if not line.strip():
        return "entry is only whitespace"
    # Strict whitespace: the stored line must already be clean, so a
    # stray pad or tab can never sneak into the judged text.
    if line != line.strip():
        return "entry has leading or trailing whitespace"
    if "\t" in line:
        return "entry contains a tab"
    if "  " in line:
        return "entry contains a run of multiple spaces"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    # Control characters: C0 range (U+0000-U+001F) and DEL (U+007F)
    # are never printable joke text; reject them outright. The
    # newline/carriage-return cases above get their own message
    # first because "single line" is the clearer diagnosis.
    for ch in line:
        code = ord(ch)
        if code < 0x20 or code == 0x7F:
            return f"entry contains control character U+{code:04X}"
    # Invisible/format characters: Unicode line/paragraph separators
    # render as line breaks the \n check misses, zero-width and BOM
    # characters pad invisibly, bidirectional controls (embeddings,
    # overrides, isolates) can visually reorder the judged text
    # without changing its bytes, C1 controls (including NEL U+0085,
    # another line break) are not printable text, and Unicode space
    # separators pad without a plain space. None can appear in a
    # clean single line.
    for ch in line:
        code = ord(ch)
        if code in (0x2028, 0x2029):
            return f"entry contains unicode line separator U+{code:04X}"
        if code in (0x200B, 0x200C, 0x200D, 0xFEFF):
            return f"entry contains zero-width/format character U+{code:04X}"
        if 0x202A <= code <= 0x202E or 0x2066 <= code <= 0x2069:
            return f"entry contains bidirectional control character U+{code:04X}"
        if 0x80 <= code <= 0x9F:
            return f"entry contains C1 control character U+{code:04X}"
        if code == 0x00A0 or 0x2000 <= code <= 0x200A or code in (0x202F, 0x205F, 0x3000):
            return f"entry contains unicode space separator U+{code:04X}"
    if len(line) > MAX_CHARS:
        return f"entry is {len(line)} chars, over the {MAX_CHARS}-char gate"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry is not UTF-8 encodable: {exc}"
    return None


def main():
    error = validate(LINE)
    if error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
